"""Check the parity classes and aggregate inward-pair selections."""
from collections import Counter,defaultdict
from itertools import combinations
import random
import networkx as nx

rng=random.Random(8301)
C=Counter()


def test(X):
    Y=set(rng.sample(list(X),rng.randint(2,len(X)-1)))
    K=nx.Graph()
    K.add_nodes_from(Y)
    U=list(nx.connected_components(X.subgraph(set(X)-Y)))
    s=max([3]+[len(c) for c in nx.cycle_basis(X)])
    feet=defaultdict(dict)
    for i,W in enumerate(U):
        for y in nx.node_boundary(X,W):
            feet[i][y]=set(X[y])&W
        for a,b in combinations(feet[i],2):
            H=X.subgraph(W|{a,b}).copy()
            if H.has_edge(a,b): H.remove_edge(a,b)
            if nx.shortest_path_length(H,a,b)<=s:K.add_edge(a,b)
    idx={x:j for j,L in enumerate(nx.connected_components(K)) for x in L}
    F=nx.Graph()
    T=set()
    for i,W in enumerate(U):
        for a in feet[i]:F.add_edge((0,i),(1,idx[a]))
        outside=X.subgraph(set(X)-W)
        for L in nx.connected_components(outside):
            letters=set(feet[i])&L
            assert len({idx[a] for a in letters})<=1
            C["true exterior class tests"]+=1
            if len(letters)>1:C["multi-label exterior tests"]+=1
        groups=defaultdict(set)
        for a,h in feet[i].items():groups[idx[a]]|=h
        for G in groups.values():
            # Different inward pairs are genuine distances in the open region.
            for a,b in combinations(G,2):
                p=nx.shortest_path(X.subgraph(W),a,b)
                assert set(p)<=W
                T.add((i,a,b))
    if F:assert nx.is_forest(F)
    C["class forests"]+=1
    C["inward terminal pairs"]+=len(T)
    if len(set(idx.values()))>1:C["several label classes"]+=1


if __name__=="__main__":
    for n in range(5,32):
        for _ in range(24):
            X=nx.path_graph(n)
            for u,v in combinations(range(n),2):
                if rng.random()<.035:X.add_edge(u,v)
            test(X)
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
