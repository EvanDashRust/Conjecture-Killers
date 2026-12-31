"""NetworkX. Flow-free primal via actual path pairs, then residual potentials."""
from collections import Counter
from itertools import combinations, product
from random import Random
from math import ceil, sqrt
import networkx as nx

rng = Random(89620)
C = Counter()


def directed(G, pos, s, t):
    # 2*, 2*+1 are the input and output. Compress unused height levels.
    endpoints = {s,t}
    A = nx.DiGraph()
    def o(v):
        return 2*v+(v not in endpoints)
    occupied = set().union(*pos)
    for v in set(G)-endpoints:
        a,b = 2*v,o(v)
        if v in occupied:
            a,b=b,a
        A.add_edge(a,b,w=0)
    for u,v in G.edges():
        A.add_edge(o(u),2*v,w=1)
        A.add_edge(o(v),2*u,w=1)
    for p in pos:
        for u,v in zip(p,p[1:]):
            A.add_edge(2*v,o(u),w=-1)
    for v in list(A):
        A.add_edge(-1,v,w=0)
    pot = nx.single_source_bellman_ford_path_length(A,-1,weight="w")
    used = {pot[o(x)] for p in pos for x in p[:-1]}
    def f(v):
        return sum(z<pot[v] for z in used)
    I={v:(f(2*v),max(f(2*v),f(o(v)))) for v in G}
    assert I[s]==(0,0) and I[t]==(len(used),len(used))
    for a,b in G.edges():
        assert I[a][0]<=I[b][1]+1 and I[b][0]<=I[a][1]+1
    return I,len(used)


def test(G0, marks):
    n=len(G0)
    G=G0.copy()
    terms=[]
    for mark in marks:
        if isinstance(mark,int):
            terms.append(mark)
        else:
            a,b=mark
            G.remove_edge(a,b)
            v=len(G)
            G.add_edges_from([(a,v),(b,v)])
            terms.append(v)
    s,t=terms
    if G.has_edge(s,t):
        return
    P=list(nx.all_simple_paths(G,s,t))
    sol=[(a,b) for a,b in combinations(P,2) if len(set(a)&set(b))==2]
    if not sol:
        return
    paths = min(sol,key=lambda p:len(p[0])+len(p[1]))
    Q=min(P,key=len)
    I,M=directed(G,paths,s,t)
    selected=[v for v in Q if I[v][1]>I[v][0]]
    assert M-sum(I[v][1]-I[v][0] for v in selected)<=len(Q)-1
    K=len(Q)+2
    R=ceil(sqrt(n/K))+2
    choices=[]
    supports=set()
    for v in selected:
        a,b=I[v]
        if b-a<=4*R:
            continue
        def mass(j):
            return sum(I[u]==(j,j) for u in G)
        l=min(range(a+2,a+R+2),key=mass)
        r=min(range(b-R-1,b-1),key=mass)
        W={u for u in G if l<=I[u][0]<=r}
        assert all(I[u][0]==I[u][1] for u in W)
        i=next(i for i,p in enumerate(paths) if v not in p)
        T=[x for x in paths[i] if x in W]
        assert len(T)==r-l+1 and set(paths[1-i]).isdisjoint(W)
        B=G0.subgraph(W)
        x,y=T[0],T[-1]
        U=nx.node_connected_component(B,x)
        assert nx.shortest_path_length(B,x,y)==r-l
        assert not U & supports
        supports.update(U)
        for u in U:
            if l<I[u][0]<r:
                assert set(G0[u]) <= U|{v}
        C["full_windows"]+=1
        choices.append([(i,p) for p in nx.all_simple_paths(B,x,y)])
    for moves in product(*choices):
        p=[list(W) for W in paths]
        for i,T in moves:
            x=p[i].index(T[0])
            y=p[i].index(T[-1])
            p[i][x:y+1]=T
        cycle=[x for x in p[0]+p[1][-2:0:-1] if x<n]
        assert len(cycle)>=3 and len(cycle)==len(set(cycle))
        assert nx.is_simple_path(G0,cycle) and G0.has_edge(cycle[0],cycle[-1])
        assert all((m in cycle if isinstance(m,int)
                    else abs(cycle.index(m[0])-cycle.index(m[1])) in (1,len(cycle)-1))
                   for m in marks)
        C['lifts']+=1
        C['changed']+=int(p[0]!=paths[0] or p[1]!=paths[1])
    C['pairs']+=1
    C['stationary']+=len(selected)


for G in nx.graph_atlas_g():
    if len(G)<=6 and nx.is_biconnected(G):
        elements=list(G)+list(G.edges())
        for _ in range(9):
            test(G,rng.sample(elements,2))
for _ in range(250):
    k=rng.randint(90,160)
    H=nx.cycle_graph(k)
    for i in range(3):
        x=rng.randint(5,k-6)
        nx.add_path(H,[x,len(H),len(H)+1,x+1])
    for i in range(4):
        H.add_edge(1,len(H))
    test(H,rng.choice([[0,2],[(0,k-1),(2,3)],[(0,k-1),2]]))
for name in sorted(C):
    print(name,C[name])
assert C["changed"] and C["full_windows"]
