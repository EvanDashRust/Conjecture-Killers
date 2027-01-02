"""Actual path and price checks for fair service, pair counts and vines.
Requires NetworkX. Run with python -B shared_fair_check.py.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

import networkx as nx


rng = Random(20270105)
count = Counter()


def check_vine(V, x, y, R, b, h):
    assert nx.is_simple_path(V,R)
    assert R[0]==x and y not in R
    l = len(R)-1
    H = V.copy()
    H.add_edge(x,y)
    assert nx.is_biconnected(H)
    # List extreme bypasses through off-route components and single chords.
    pos={z:i for i,z in enumerate(R)}
    ears=[]
    for a,d in H.edges:
        if a in pos and d in pos and abs(pos[a]-pos[d])>1:
            s,t=sorted((pos[a],pos[d]))
            ears.append((s,t,[R[s],R[t]]))
    other = H.subgraph(set(H)-set(R))
    for U in nx.connected_components(other):
        adj={pos[z]:v for v in U for z in H[v] if z in pos}
        s,t=min(adj),max(adj)
        if t-s>1:
            Q=nx.shortest_path(H.subgraph(U),adj[s],adj[t])
            ears.append((s,t,[R[s]]+Q+[R[t]]))
    vine=[]
    while not vine or vine[-1][1]<l:
        bound=1 if not vine else vine[-1][1]
        q=max((z for z in ears if z[0]<bound),key=lambda v:v[1])
        assert q[1]>bound
        vine.append(q)
    count["actual vines"]+=1
    if len(vine)==1:
        assert l<=2*b
        return
    arcs=[]
    for parity in range(2):
        Q=[x]
        last=0
        for s,t,E in vine[parity::2]:
            Q+=R[last+1:s+1]+E[1:]
            last=t
        Q+=R[last+1:]
        assert nx.is_simple_path(H,Q)
        arcs.append(Q)
    A,B=arcs
    assert set(A)&set(B)=={x,R[-1]}
    assert len(A)+len(B)-2<=2*b
    C=set(A)|set(B)
    raw=[R[s:t+1] for (_,t,_),(s,_,_) in zip(vine,vine[1:])]
    distances=nx.single_source_shortest_path(H.subgraph(set(H)-{x}),y)
    access=min((p for v,p in distances.items() if v in C or v in R),key=len)
    k0=-1
    if access[-1] not in C:
        k0=next(k for k,q in enumerate(raw) if access[-1] in q[1:-1])
        q=raw[k0]
        access+=q[q.index(access[-1])+1:]
        count["interior access extensions"]+=1
    assert nx.is_simple_path(V,access) and x not in access
    if access[-1] not in B:
        A,B=B,A
    v=B.index(access[-1])
    w=len(access)-1
    assert v>0
    intervals=[]
    for i,q in enumerate(raw):
        if q[0] in B:
            q=q[::-1]
        u1,v1=A.index(q[0]),B.index(q[-1])
        assert len(q)-1<=2*b
        intervals.append((u1,v1,q))
        if i>=2:
            t=intervals[i-2]
            assert u1>t[0] and v1>t[1]
    early,late=[],[]
    for j,(u1,v1,q) in enumerate(intervals):
        if j==k0:
            continue
        if v1<=v:
            early.append(j)
        else:
            P=A[:u1+1]+q[1:]+B[v:v1][::-1]+access[-2::-1]
            assert P[0]==x and P[-1]==y and nx.is_simple_path(V,P)
            assert b-h<=u1+v1+len(q)-1-v+w==len(P)-1<=b
            late.append(j)
            count["backward access terminal paths"]+=1
    for parity in (0,1):
        use=[i for i in early if i%2==parity]
        if not use:
            continue
        cur=0 if len(use)%2 else 1
        P=[x]
        last=0
        for i in use:
            u1,v1,q=intervals[i]
            where=[u1,v1]
            walk=[q,q[::-1]][cur]
            chosen=[A,B][cur]
            P+=chosen[last+1:where[cur]+1]+walk[1:]
            cur=1-cur
            last=where[cur]
        assert cur==1 and v>=last
        P+=B[last+1:v+1]+access[-2::-1]
        assert P[0]==x and P[-1]==y and nx.is_simple_path(V,P)
        assert b-h<=len(P)-1<=b
        count["forward access terminal paths"]+=1
    moves=[]
    for i,j in zip(late[::2],late[1::2]):
        assert j==i+1
        u1,v1,q=intervals[i]
        u2,v2,q2=intervals[j]
        s,t,E=vine[j]
        assert y not in E
        delta=t-s-len(E)+1
        z=v1+u2 if raw[i][0] in A else u1+v2
        assert delta==u1+v1+len(q)-1+u2+v2+len(q2)-1-2*z
        assert t-s<=2*b
        if delta>0:
            moves.append((s,t,E,delta))
        count["paired vine identities"]+=1
    amounts=Counter(x[3] for x in moves)
    assert max(amounts.values(),default=0)<=h+1
    assert l<=12*b+sum(z[3] for z in moves)
    if moves:
        count["positive vine lists"]+=1
    if len(moves)<=10:
        masks=range(1<<len(moves))
    else:
        masks=[0,(1<<len(moves))-1]+[rng.randrange(1<<len(moves)) for _ in range(100)]
    for mask in masks:
        P=list(R)
        drop=0
        for j,(s,t,E,d) in reversed(list(enumerate(moves))):
            if mask>>j&1:
                P[s:t+1]=E
                drop+=d
        assert nx.is_simple_path(V,P) and y not in P
        assert len(P)+drop==len(R)
        count["simultaneous vine substitutions"]+=1


def graph_tests():
    for H in nx.graph_atlas_g():
        if len(H)<3 or not nx.is_biconnected(H):
            continue
        x,y=rng.choice(list(H.edges))
        V=H.copy()
        V.remove_edge(x,y)
        costs={len(P)-1 for P in nx.all_simple_paths(V,x,y)}
        r=rng.choice(sorted(set(V)-{x,y}))
        paths=[P for P in nx.all_simple_paths(V,x,r) if y not in P and len(P)>=3]
        for P in paths[:6]:
            check_vine(V,x,y,P,max(costs),max(costs)-min(costs))
    # Long zigzags with prescribed gradual variation. Each terminal route
    # traverses one rung, since every intervening cut has only two edges.
    for a in range(3,42):
        for H0 in (0,2,5):
            x,y,r="x","y","r"
            A=[x]+[(0,i) for i in range(1,a+2)]+[r]
            B=[x,y]+[(1,i) for i in range(2,a+2)]+[r]
            V=nx.Graph()
            nx.add_path(V,A)
            nx.add_path(V,B[1:])
            P=A[:3]
            side=0
            h=0
            for i in range(2,a+2):
                l=2*a+4-2*i
                d=rng.randint(0,min(H0,l-1))
                h=max(h,d)
                arm=[A[i]]+[(2,i,j) for j in range(l-d-1)]+[B[i]]
                nx.add_path(V,arm)
                if side:
                    arm.reverse()
                side=1-side
                P+=arm[1:]+[[A,B][side][i+1]]
            check_vine(V,x,y,P,2*a+3,h)
            count["long weighted ladders"]+=1

def progression_tests():
    for m in range(20,200,3):
        for _ in range(20):
            T=rng.randint(1,m//3)
            S=sorted(rng.sample(range(m+1),rng.randint(1,min(20,m))))
            credits=defaultdict(set)
            total=0
            for i in S:
                Z=set(range(1,m+1))-{j-i for j in S}
                r={}
                for d in range(1,2*T+1):
                    k=0
                    while (k+1)*d in Z:
                        k+=1
                        loc=i+k*d
                        assert 1<=loc<=2*m and loc not in credits[d]
                        credits[d].add(loc)
                    r[d]=k
                B=sum(r.values())
                total+=B
                X=[]
                sums={0}
                for _ in range(25):
                    t=rng.randint(1,T)
                    inc={a+t for a in sums}
                    if inc<=Z:
                        sums |=inc
                        X.append(t)
                mu=Counter(X)
                bil=Counter()
                for x,y in combinations(sorted(mu),2):
                    bil[x+y]+=min(mu[x],mu[y])
                assert all(k<=r[d] for d,k in bil.items())
                q=sum(sum(n>=j for n in mu.values())**2
                      for j in range(1,max(mu.values(),default=0)+1))
                assert q==len(X)+2*sum(bil.values())<=3*B
                assert len(X)<=B
                assert len(X)**2<=3*B*max(mu.values(),default=0)
                count["independent shortening lists"]+=1
            assert total<=4*m*T
            count["progression budgets"]+=1


def pole_tests():
    for K in range(1,15):
        for s in range(1,100):
            nodes=list(range(4*s+1))
            G=nx.path_graph(nodes)
            right=4*s
            pairs=[]
            for i in range(s):
                if i and i%K==0:
                    right-=1
                pairs.append((i,right))
            retained=pairs[::K]
            if len(retained)%2:
                retained.pop()
            P=[]
            for idx,(x,y) in enumerate(retained):
                arm=[x]+[("ear",idx,j) for j in range(y-x-1)]+[y]
                nx.add_path(G,arm)
                if idx%2:
                    arm.reverse()
                if not P:
                    P=list(arm)
                else:
                    start=P[-1]
                    step=1 if arm[0]>start else -1
                    P+=list(range(start+step,arm[0],step))+arm
            if P:
                assert nx.is_simple_path(G,P)
            if s>=8*K:
                assert len(P)-1>=s*s/(8*K)
            count["nested actual zigzags"]+=1
    for n in range(6,63):
        for triangle in (False,True):
            X=nx.path_graph(n+1)
            y=n
            if triangle:
                X.add_edge(n-3,n-1)
            sources=[v for v in range(1,n) if X.degree(v)==2]
            assert len(sources)>=2
            for v in sources:
                X.add_edge(v,("q",v))
            labels={y}|{("q",v) for v in sources}
            F=nx.relabel_nodes(X,{v:"z" for v in labels})
            if F.number_of_edges()!=X.number_of_edges():
                assert len(set(X[n-1])&labels)>=2
                count["folded duplicates"]+=1
            else:
                assert all(F.degree(v)>=3 for v in F if v not in (0,"z"))
                assert F.degree("z")>=3
                F.remove_node(0)
                assert min(dict(F.degree()).values())>=2
                assert sum(d==2 for _,d in F.degree())<=1
                # Every 4-cycle with apex opens to a physical power.
                hits=0
                for cyc in nx.simple_cycles(F,length_bound=4):
                    if len(cyc)!=4:
                        continue
                    assert "z" in cyc
                    u=cyc.index("z")
                    path=cyc[u+1:]+cyc[:u]
                    a,b=[next(iter(set(X[v])&labels)) for v in (path[0],path[-1])]
                    assert a!=b and nx.is_simple_path(X,[a]+path+[b])
                    hits+=1
                assert hits
                count["actual powered fold openings"]+=hits


if __name__=="__main__":
    graph_tests()
    progression_tests()
    pole_tests()
    for key in sorted(count):
        print(key,count[key])
