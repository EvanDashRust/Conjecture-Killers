"""Finite controls for the angular-label and seed arguments."""
from collections import Counter
import random

import networkx as nx

C=Counter()
rng=random.Random(90372)


def seeds():
    for k in range(7,42):
        p=list(range(k))
        spine=[("w",j) for j in range(k)]
        G=nx.Graph()
        nx.add_path(G,p+["y",0])
        nx.add_path(G,spine)
        ylegs=set()
        for i,z in enumerate(spine):
            if i in (0,k-1) or rng.randrange(3):G.add_edge(i,z)
            if rng.randrange(3):
                a,b=("a",i),("b",i)
                nx.add_path(G,[z,a,b,"y"])
                G.add_edge(a,"y")
                ylegs.update((a,b))
        K=set(spine)
        boundary=nx.node_boundary(G,K)
        out=nx.subgraph_view(G,filter_node=lambda u:u not in K)
        assert boundary<=nx.node_connected_component(out,"y")
        for v in boundary-{0}:
            F=nx.shortest_path(G.subgraph(K|{0,v}),0,v)
            if v in ylegs:F=F[:-1]
            assert set(F[1:-1])<=K
            assert F[-1] in set(p)|K
            if F[-1] in K:
                tail=nx.shortest_path(G.subgraph(ylegs|{"y",F[-1]}),F[-1],"y")
                assert nx.is_simple_path(G,F+tail[1:])
            C["core seeds and true short tails"]+=1


def sorted_progress():
    for _ in range(800):
        levels=[]
        for j in range(35):
            h=rng.randint(0,j)
            prev=min(rng.sample(levels,h)) if h else 0
            levels.append(prev+h+1)
            levels.sort()
            assert all(x<=2*(i+1) for i,x in enumerate(levels))
            C["ordered joint insertions"]+=1


def fans():
    for r in range(1,13):
        for where in range(2*r+1):
            G=nx.Graph()
            q=list(range(2*r+1))
            nx.add_path(G,q)
            x=100
            nx.add_path(G,[x,101,102,103,where])
            # Active network between 101 and 103, options of length 1 and 2.
            G.add_edge(101,103)
            for arm in [[x,101,103,where],[x,101,102,103,where]]:
                suffix=q[where+1:] if where<2*r else q[:-1][::-1]
                assert nx.is_simple_path(G,arm+suffix)
                C["fan continuations with retained alternatives"]+=1


if __name__=="__main__":
    seeds()
    sorted_progress()
    fans()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
