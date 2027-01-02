"""Finite geometry of retained and released strips."""
from collections import Counter
from itertools import combinations
import random

import networkx as nx
from radial_exchange_check import crossing

stats=Counter()
rng=random.Random(824)


def check(G,s,t):
    ps=list(nx.all_simple_paths(G,s,t))
    menu=sorted({len(p)-1 for p in ps})
    for a,b in zip(menu,menu[1:]):
        if b-a<2:
            continue
        es=list(crossing(ps,a))
        if not es:
            raise AssertionError("missing crossing")
        best=min(h[0] for h in es)
        for M,U,V,P,S in es:
            if M!=best:
                continue
            ell,L=len(U)-1,len(V)-1
            H0=len(P)+len(S)+L-a
            low={}
            stats["minimum exchanges"]+=1
            for r1 in range(len(P)+1):
                for r2 in range(len(S)+1):
                    p=len(P)-r1
                    q=len(S)-r2
                    prefix=P[:p]
                    suffix=S[len(S)-q:]
                    i0=(P+V)[p]
                    i1=(V+S)[-q-1]
                    F=set(prefix+suffix)
                    J=G.subgraph(set(G)-F)
                    r=r1+r2
                    A=a-len(F)
                    costs=[]
                    Z=set()
                    for path in nx.all_simple_paths(J,i0,i1):
                        full=prefix+path+suffix
                        assert nx.is_simple_path(G,full)
                        assert len(full)-1<=a or len(full)-1>=b
                        costs.append(len(path)-1)
                        if len(path)-1<=A:
                            Z.update(path)
                    assert min(costs)<=A and max(costs)>=b-len(F)
                    if r1:
                        assert low[r1-1,r2] <= Z
                    if r2:
                        assert low[r1,r2-1] <= Z
                    assert not Z.intersection(F)
                    low[r1,r2]=Z
                    stats["released states"]+=1
                    if 2*r+max(0,abs(r1-r2)-ell)+1>=H0:
                        continue
                    j=(L+min(ell,abs(r1-r2)))//2
                    w=V[j] if r1>=r2 else V[L-j]
                    d=nx.shortest_path_length(J,w,i0)+nx.shortest_path_length(J,w,i1)
                    assert d>=L-r-max(0,abs(r1-r2)-ell)-1>A
                    assert w not in Z
                    W=set(nx.node_connected_component(J.subgraph(set(J)-Z),w))
                    assert len(set(nx.node_boundary(J,W)) & Z)>=2
                    k=int(bool(p))+int(bool(q))
                    E=sum(len(set(G[v])&W) for v in F)
                    assert E<=k+sum(G.degree(v)-2 for v in F)
                    stats["protected components"]+=1
                    stats["unbalanced release tests"]+=abs(r1-r2)>ell
                    stats["positive released lengths"]+=r>0


if __name__=="__main__":
    for G in nx.graph_atlas_g():
        if 3<=len(G)<=7 and nx.is_biconnected(G) and G.size()<=10:
            for s,t in combinations(G,2):
                check(G,s,t)
    for _ in range(140):
        n=rng.randrange(8,20)
        G=nx.cycle_graph(n)
        for j in range(3):
            u,v=rng.sample(range(n),2)
            nx.add_path(G,[u,*range(len(G),len(G)+rng.randrange(3)),v])
        check(G,*rng.sample(range(n),2))
    for t in range(9,24):
        G=nx.cycle_graph(t)
        A=[0,*range(t,t+5)]
        B=[1,*range(t+5,t+11)]
        nx.add_path(G,A)
        nx.add_path(G,B)
        check(G,A[-1],B[-1])
    for i in sorted(stats):
        print(i,stats[i])
    print("All checks passed")
