"""Short W-ear, marking coordinates, dual-cut exponents and leaf-growth controls."""
from fractions import Fraction as F
from itertools import combinations,product
from random import Random
from check_cheap_terminal_marker import joined,flood,paths,edge,core

def distances(G,S):
    d={x:0 for x in S}
    todo=list(S)
    for x in todo:
        for y in G[x]:
            if y not in d:
                d[y]=d[x]+1
                todo.append(y)
    return d

def ear_controls():
    graphs=trials=tests=ineq=0
    for n in range(3,6):
        all_edges=list(combinations(range(n),2))
        V=set(range(n))
        for bits in product([0,1],repeat=len(all_edges)):
            G=joined(n,[e for e,w in zip(all_edges,bits) if w])
            D=[distances(G,[s]) for s in V]
            if len(D[0])<n:continue
            graphs+=1
            for w in range(2,n):
                for subset in combinations(range(n),w):
                    W=set(subset)
                    if len(list(flood(G,W)))!=1:continue
                    trials+=1
                    for U in flood(G,V-W):
                        ears=[q for q in paths(G,W,W,U) if len(q)>2]
                        if not ears:continue
                        m=min(map(len,ears))
                        for r in ears:
                            if len(r)!=m or r[0]>r[-1]:continue
                            for close in paths(G,[r[-1]],{r[0]},W-{r[0],r[-1]}):
                                C=r+close[1:-1]
                                nC=len(C)
                                assert len(set(C))==nC
                                tests+=1
                                for i,j in combinations(range(nC),2):
                                    assert D[C[i]][C[j]]>=min(j-i,nC-(j-i))-(len(close)-1)
                                    ineq+=1
                            for i,x in enumerate(r):
                                assert min(D[x][y] for y in W)==min(i,len(r)-1-i)
    print("connected graphs, connected W, closed shortest ears, inequalities",graphs,trials,tests,ineq)

def coordinate_controls():
    rng=Random(182970)
    checks=far=near=0
    for rnd in range(6000):
        n=11
        P=set(range(6))
        E={(i,i+1) for i in range(5)}
        circle=bool(rnd%2)
        if circle:E.add((0,5))
        E|={e for e in combinations(range(n),2) if rng.random()<.13}
        G=joined(n,E)
        V=distances(G,[0]).keys()
        D={s:distances(G,[s]) for s in V}
        def rail(i,j):
            return min(abs(i-j),6-abs(i-j)) if circle else abs(i-j)
        discrepancy=max(rail(i,j)-D[i][j] for i in P for j in P)
        pi={x:min(P,key=lambda i:(D[x][i],i)) for x in V}
        for i in P:
            for x in V:
                assert rail(i,pi[x])<=2*D[i][x]+discrepancy
        Z0={x for x in V if rng.random()<.28}
        T=core(G,P-Z0,V-Z0)
        if not T:continue
        i={x:x for x in T&P}
        radius=1
        for U in flood(G,T-P):
            contacts=set().union(*(G[x] for x in U))&(T&P)
            assert contacts
            c=min(contacts)
            radius=max([radius]+[rail(t,v) for t in contacts for v in contacts])
            for x in U:i[x]=c
        for x in T:
            for y in G[x]&T:
                radius=max(radius,rail(i[x],i[y]))
        original={}
        for x in T:
            for z in G[x]&Z0:
                original[(x,z)]=x
        for W in flood(G,V-Z0-T):
            bound=set().union(*(G[x] for x in W))-W
            if not bound&T:continue
            assert len(bound&T)==1
            j=next(iter(bound&T))
            for x in W:
                for z in G[x]&Z0:
                    original[(x,z)]=j
        Z=Z0|{x for x in T if rng.random()<.33}
        T2=core(G,P-Z,V-Z)
        assert T2<=T
        for W in flood(G,V-Z-T2):
            bound=set().union(*(G[x] for x in W))-W
            if not bound&T2:continue
            assert len(bound&T2)==1
            a=next(iter(bound&T2))
            for x in W:
                for z in G[x]&Z:
                    if z in Z0:
                        b=original[(x,z)]
                        assert rail(i[a],i[b])<=radius
                        assert abs(rail(i[a],pi[z])-rail(i[b],pi[z]))<=radius
                        if rail(i[b],pi[z])>1:far+=1
                        else:near+=1
                    else:
                        assert rail(i[a],i[z])<=radius
                    checks+=1
    print("later-cut label edges, far, near",checks,far,near)

def exponents():
    for D in [1,2,4,16,100]:
        depth=1000*(D+1)
        a=F(1,10**6)
        assert 8*a<F(1,10**4)
        assert F(1,1000)<F(4,1000)<F(8,1000)<F(1,100)-4*a-8*a
        assert F(2,100)+16*a<F(21,1000)
        assert F(5,100)-F(21,1000)-6*a>F(25,1000)
        assert F(95,100)<F(96,100)<F(97,100)<1-8*a
        assert depth*F(4,1000)+1-a>D
        assert 1-4*a<1-2*a<1-a
        assert 1+(1-4*a)-(1-2*a)<1-a
        assert F(21,1000)+3*(1-F(9,10))==F(321,1000)
        for v in [F(1,10**5),F(1,10**9)]:
            # Largest growing parameter over the finite sequence.
            assert 8*v/(2*10**4)<v/2
            assert v/(2*10**4)<a
            K=4*10**4
            nu1=v/(4*K)
            assert 0<2*nu1<v/K<v
            sigma=nu1/100
            theta=sigma/100
            e=theta/1000
            assert (1+2*theta)*(1-sigma/2)<1-8*e
            assert (1+2*theta)*(1-sigma)<1-7*e
            assert 1+theta+e<1+2*theta
            assert 1-a+e<1-a/4
            assert 83*e<1
    print("stage exponents, weighted loss and mesh rescaling passed")

if __name__=='__main__':
    ear_controls();coordinate_controls();exponents()
