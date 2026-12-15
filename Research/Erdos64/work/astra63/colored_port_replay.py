"""Check connected physical transition graphs on small hosts and subdivided cores."""
from itertools import combinations,product
from math import gcd
import networkx as nx
from multiport_kill_test import path_masks


def check(g):
    pts=[p for p,row in enumerate(g) if len(row)==2]
    if len(pts)<2:
        return 0,0
    allowed=nx.Graph()
    allowed.add_nodes_from(pts)
    strict=allowed.copy()
    for x,y in combinations(pts,2):
        costs={s.bit_count()-1 for s in path_masks(g,x,y)}
        divisor=gcd(*(n-min(costs) for n in costs))
        if divisor in (1,2):
            allowed.add_edge(x,y)
            strict.add_edge(x,y)
        elif y in g[x]:
            allowed.add_edge(x,y)
    assert nx.is_connected(allowed)
    return 1,int(not nx.is_connected(strict))


def main():
    cases=[]
    for G in nx.graph_atlas_g():
        if len(G)>=3 and nx.is_biconnected(G):
            cases.append([set(G[i]) for i in range(len(G))])
    total=exceptions=0
    for g in cases:
        a,b=check(g)
        total+=a
        exceptions+=b
    print("atlas through seven, hosts with at least two ports",total,"need adjacency",exceptions)
    edges=list(combinations(range(4),2))
    total=exceptions=0
    for lengths in product((1,2,3,4),repeat=6):
        g=[set() for _ in range(4)]
        for (i,j),length in zip(edges,lengths):
            for _ in range(length-1):
                new=len(g)
                g.append({i})
                g[i].add(new)
                i=new
            g[i].add(j)
            g[j].add(i)
        a,b=check(g)
        total+=a
        exceptions+=b
    print("K4 subdivisions, six lengths from one through four",total,"need adjacency",exceptions)


if __name__=="__main__":
    main()
