"""Trace the source rule and label connectivity on actual rooted networks."""
from itertools import combinations
from collections import Counter
import random

import networkx as nx

C=Counter()
rng=random.Random(755456)


def example(n):
    P=list(range(n))
    W=[("w",i) for i in range(n)]
    G=nx.path_graph(P)
    G.add_edge(0,"y")
    G.add_edge(n-1,"y")
    nx.add_path(G,W)
    G.add_edge(0,W[0])
    G.add_edge(n-1,W[-1])
    for i,j in enumerate(W):
        if rng.randrange(4)==0:G.add_edge(i,j)
        nx.add_path(G,[j,("v",i),"y"])
    for i,j in combinations(W,2):
        if rng.random()<.012:G.add_edge(i,j)
    A=set(W)|{("v",i) for i in range(n)}
    H=G.subgraph(A|{0})
    D=nx.single_source_shortest_path_length(H,0)
    Z=set(rng.sample(W,rng.randrange(1,n//4)))
    visit=[i for i,x in enumerate(W) if x in Z]
    lengths=[b-a for a,b in zip([-1]+visit,visit+[n])]
    assert sum(lengths)==n+1 and max(lengths)>=sum(lengths)/(len(Z)+1)
    for K in nx.connected_components(G.subgraph(A-Z)):
        if not K.intersection(W):continue
        labels=set(nx.node_boundary(G,K))
        assert labels<=set(P)|Z|{"y"}
        outside=nx.subgraph_view(G,filter_node=lambda v:v not in K)
        assert labels<=nx.node_connected_component(outside,"y")
        a=0 if 0 in labels else min(labels.intersection(Z),key=D.get)
        p=nx.shortest_path(H,0,a)
        assert not K.intersection(p)
        assert labels.intersection(p)=={a}
        C["nearest source prefixes"]+=1
        for b in labels-{a}:
            route=nx.shortest_path(G.subgraph(K|{a,b}),a,b)
            old=p+route[1:]
            if b in Z:
                old+=[("v",b[1]),"y"]
                C["actual joint appendages"]+=1
            assert nx.is_simple_path(G,old)
            if b in P:
                assert set(old).intersection(P)=={0,b}
                C["true P crossings"]+=1
            else:
                assert set(old).intersection(P)=={0}
                C["true y approaches"]+=1
    C["passage split identities"]+=1


if __name__=="__main__":
    for n in range(12,50):
        for _ in range(8):example(n)
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
