"""Finite controls for scanning, simultaneous residuals and marked exits."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random
import networkx as nx
import z3

rng=Random(64103)
C=Counter()


def scan(F):
    # One breadth-first scan is a scan-first forest.
    H=nx.Graph()
    H.add_nodes_from(F)
    for U in nx.connected_components(F):
        H.add_edges_from(nx.bfs_edges(F,min(U)))
    assert nx.is_forest(H)
    return H


def parts(G,S):
    return {frozenset(j) for j in nx.connected_components(G.subgraph(set(G)-set(S)))}


def certificates():
    for F in nx.graph_atlas_g():
        if not 2<=len(F)<=7:continue
        rem=F.copy()
        U=nx.Graph()
        U.add_nodes_from(F)
        for k in range(1,4):
            H=scan(rem)
            rem.remove_edges_from(H.edges())
            U.add_edges_from(H.edges())
            assert U.size()<=k*(len(F)-1)
            for S in combinations(F,k-1):
                assert parts(U,S)==parts(F,S)
                C['vertex deletion comparisons']+=1
        C['scan graphs']+=1


def torso():
    for n in range(5,10):
        for _ in range(6):
            H=nx.cycle_graph(n)
            F=H.copy()
            T=H.copy()
            y=n
            # Cheap lifts meeting one another at a common high vertex.
            for j in range(3):
                for x in rng.sample(range(n),rng.randint(2,n)):
                    T.add_edge(y+j,x)
            T.add_edges_from([(y,y+1),(y+1,y+2)])
            routes={}
            for x,z in combinations(H,2):
                if H.has_edge(x,z):continue
                K=T.subgraph({x,z,y,y+1,y+2})
                if not nx.has_path(K,x,z):continue
                P=nx.shortest_path(K,x,z)
                if len(P)>4:continue
                routes[x,z]=P
                F.add_edge(x,z)
            bad=next((S for S in combinations(F,2) if len(parts(F,S))>1),None)
            if bad:
                for center in bad:
                    nbrs=[next(x for x in U if H.has_edge(x,center)) for U in parts(F,bad)]
                    G=T.subgraph(set(T)-set(bad))
                    for i,j in combinations(nbrs,2):
                        if not nx.has_path(G,i,j):continue
                        assert nx.shortest_path_length(G,i,j)>3
                        C['long turns']+=1
                continue
            J=H.copy()
            cnt=0
            for _ in range(3):
                R=scan(F)
                F.remove_edges_from(R.edges())
                for x,z in R.edges():
                    edge=tuple(sorted((x,z)))
                    if edge in routes:
                        nx.add_path(J,routes[edge])
                        cnt+=len(routes[edge])-2
            assert J.size()<=H.size()+9*(len(H)-1)
            if cnt>len(set(J)-set(H)):C['intersecting lifts']+=1
            for S in combinations(J,2):
                assert any(set(H)-set(S)<=U for U in parts(J,S))
                C['restored deletions']+=1


def links(path):
    return list(zip(path,path[1:]))


def gates(G,K,red):
    A=nx.DiGraph()
    def add(x,y,c=100,w=0):
        A.add_edge(x,y,capacity=c,weight=w)
    Z={frozenset(K[i][-2:]) for i in red}
    for x in G:
        add((x,0),(x,1),1,1)
        if x<len(K):add((x,1),'t')
        else:
            for y in G[x]:
                if frozenset((x,y)) not in Z:add((x,1),(y,0))
    for i in red:
        add('s',('o',i),2)
        for u in K[i][-2:]:add(('o',i),(u,0),1)
    f=Counter()
    for i in red:
        base=['s',('o',i)]
        for u in K[i][-2::-1]:base.extend([(u,0),(u,1)])
        f.update(links(base+['t']))
    R=nx.DiGraph()
    for x,y in A.edges:
        if A[x][y]['capacity']>f[x,y]:R.add_edge(x,y)
        if f[x,y]:R.add_edge(y,x)
    return A,R,f


def packing(sets):
    lp=z3.Optimize()
    N=len(sets)
    B=[z3.Real(f'p{i}') for i in range(N)]
    union=set.union(*sets)
    Y={x:z3.Real(f'y{x}') for x in union}
    for i,H in enumerate(sets):
        lp.add(B[i]>=0,z3.Sum([Y[x] for x in H])>=1)
    for x in union:
        lp.add(Y[x]>=0,z3.Sum([B[i] for i,H in enumerate(sets) if x in H])<=1)
    p=z3.Sum(B)
    lp.add(p==z3.Sum(list(Y.values())))
    assert lp.check()==z3.sat
    M=lp.model()
    def rat(x):
        y=M.eval(x)
        return Fraction(y.numerator_as_long(),y.denominator_as_long())
    value=rat(p)
    weights={x:rat(y) for x,y in Y.items()}
    vals=[rat(b) for b in B]
    assert sum(vals)==value==sum(weights.values())
    assert all(sum(weights[x] for x in S)>=1 for S in sets)
    assert all(sum(v for v,S in zip(vals,sets) if x in S)<=1 for x in union)
    return value,vals

def flow(X,K,red,records):
    A,R,f=gates(X,K,red)
    for W,S in records:
        assert W[0]=='s' and W[-1]=='t'
        assert all(R.has_edge(x,y) for x,y in links(W))
        assert len(W)==len(set(W))
        assert {v[0] for v in W[2:-1]}<=S
    value,B=packing([S for W,S in records])
    h=f.copy()
    for (W,S),b in zip(records,B):
        for i,j in links(W):
            if A.has_edge(i,j):h[i,j]+=b
            else:h[j,i]-=b
    for i,j in h:
        assert 0<=h[i,j]<=A[i][j]['capacity']
    assert sum(b for (i,j),b in h.items() if i=='s')==len(red)+value
    fprice=sum(A[i][j]['weight']*b for (i,j),b in h.items())
    amount=len(red)+int(value)
    A.nodes['s']['demand']=-amount
    A.nodes['t']['demand']=amount
    price,flow=nx.network_simplex(A)
    assert price<=fprice
    two=0
    for i in red:
        if flow['s']['o',i]!=2:continue
        two+=1
        sides=[]
        for x in K[i][-2:]:
            assert flow['o',i][x,0]==1
            W=[x]
            while x>=len(K):
                y=next(j for j in A[x,1] if flow[x,1][j])
                x=y[0]
                W.append(x)
            sides.append(W)
        path=sides[0][::-1]+sides[1]
        assert len(set(path))==len(path)
        assert all(X.has_edge(a,b) for a,b in links(path))
        C['integral marked ears']+=1
    assert two>=int(value)
    C['exact primal-dual tests']+=1
    C['fractional optima']+=value.denominator>1

def residuals():
    for n in range(3,10):
        # Use contiguous P names and disjoint internal sites.
        K=[[i,2*n+3*i,2*n+3*i+1,2*n+3*i+2] for i in range(2*n)]
        red=list(range(n))
        for trial in range(6):
            X=nx.path_graph(2*n)
            for W in K:nx.add_path(X,W)
            records=[]
            for i in red:
                x,u,v,w=K[i]
                W=['s',('o',i),(w,0),(w,1)]
                if (i+trial)%2==0:
                    X.add_edge(w,u)
                    W.extend([(u,0),(v,1)])
                    C['reversals in common network']+=1
                src=W[-1][0]
                y=n+i
                # Overlap on the odd cycle at n odd forces a half-integral optimum.
                rings=[9*n+i,9*n+(i+1)%n] if not trial else rng.sample(
                    range(9*n,10*n),rng.randrange(1,n))
                tail=[src]+rings+K[y][::-1]
                nx.add_path(X,tail)
                for x in tail[1:]:
                    W.extend([(x,0),(x,1)])
                W.append('t')
                records.append((W,set(K[i]+tail)))
            flow(X,K,red,records)
            C['blue initial paths']+=len(records)
            # Blue trace meeting an initial red trace on an unoccupied site.
            for i in range(n):
                y=n+i
                a=10*n+i
                X.add_edge(a,K[i][-1])
                X.add_edge(a,K[y][-1])
                W=['s',('o',i)]
                for x in [K[i][-1],a]+K[y][::-1]:
                    W.extend([(x,0),(x,1)])
                W.append('t')
                records.append((W,set(K[i]+[a]+K[y])))
                C['early meetings']+=1
            flow(X,K,red,records)


def layers():
    for _ in range(200):
        n=rng.randrange(100,700)
        A=list(range(n))
        rng.shuffle(A)
        score=[]
        for i,y in enumerate(A):
            score.append(1+max([s for j,s in enumerate(score) if A[j]<y],default=0))
        for r in set(score):
            row=[i for i,s in enumerate(score) if s==r]
            assert all(A[x]>A[y] for x,y in links(row))
            t=rng.randrange(2,6)
            picked=set()
            for k in range(0,len(row)-t+1,t):
                I=row[k:k+t]
                U=set(range(I[0],I[-1]+1))
                V=set(range(n+A[I[-1]],n+A[I[0]]+1))
                assert not picked&(U|V) and not U&V
                picked.update(U|V)
                C['disjoint ordered groups']+=1
            assert len(picked)<=2*n
    for den in range(10,160):
        for q in [Fraction(21,10),Fraction(9,4),Fraction(7,3)]:
            eps=Fraction(1,den)
            a=Fraction(1,2)-eps/(4*q)
            rho=eps/4
            assert q*(1-a)-rho==q/2
            assert q*a==q/2-eps/4
            C['exact thresholds']+=1


if __name__=='__main__':
    assert __debug__
    certificates()
    torso()
    residuals()
    layers()
    assert C['fractional optima'] and C['intersecting lifts']
    for k in sorted(C):print(k,C[k])
