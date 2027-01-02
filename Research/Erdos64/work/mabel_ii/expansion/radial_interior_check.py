"""Rooted branch and joint interval controls for interior contacts."""
from itertools import product,combinations
import random
from collections import Counter

import networkx as nx

rng=random.Random(1322)
C=Counter()


def groups():
    for m in range(2,10):
        for arr in product(range(3),repeat=m):
            alive=set(range(m))
            taken=[]
            while True:
                pairs=[(j-i,i,j) for i,j in combinations(sorted(alive),2)
                       if arr[i]==arr[j]]
                if not pairs:break
                d,a,b=max(pairs)
                assert all(b<x or a>y for x,y in taken)
                taken.append((a,b))
                alive-=set(range(a,b+1))
            used=[arr[a] for a,b in taken]+[arr[i] for i in alive]
            assert len(used)==len(set(used))
            C["greedy disjoint interval allocations"]+=1


def roots():
    for m in range(4,18):
        for _ in range(20):
            G=nx.path_graph(m)
            for a,b in combinations(range(m),2):
                if rng.random()<.06:G.add_edge(a,b)
            parts=[]
            for x in G:
                H=nx.subgraph_view(G,filter_node=lambda v:v!=x)
                for J in nx.connected_components(H):
                    if 0 not in J:parts.append((x,J))
            for (a,A),(b,B) in combinations(parts,2):
                assert not (A&B) or A<=B or B<=A
                if a in B:assert A<B
                if b in A:assert B<A
                C["rooted branch comparisons"]+=1


if __name__=="__main__":
    roots()
    groups()
    for k in sorted(C):print(k,C[k])
    print("All checks passed")
