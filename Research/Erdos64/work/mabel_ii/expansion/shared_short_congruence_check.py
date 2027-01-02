"""Finite checks for shared_short_congruence.md."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random
import networkx as nx

counts = Counter()
rng = Random(840)


def edge(a,b):
    return min(a,b), max(a,b)


def verify(T,x,y):
    G = T.copy()
    G.remove_edge(x,y)
    interior = sorted(set(T)-{x,y})
    shores = []
    for r in range(1,len(interior)):
        for A in combinations(interior,r):
            side = {x,*A}
            edges = {edge(u,v) for u,v in nx.edge_boundary(G,side)}
            if len(edges) == 2:
                shores.append((side,edges))
    for (A,E),(B,F) in zip(shores,shores[1:]):
        assert A < B and E.isdisjoint(F)
    bands = []
    last = {x}
    for A,E in shores:
        bands.append(A-last)
        last = A
    bands.append(set(T)-last-{y})
    label = {v:i for i,B in enumerate(bands) for v in B}
    assert all(len(B)>=2 and nx.is_connected(G.subgraph(B)) for B in bands)
    paths = list(nx.all_simple_paths(G,x,y))
    for p in paths:
        order = [label[i] for i in p[1:-1]]
        assert sorted(order) == order and set(order) == set(range(len(bands)))
        sleeve = {edge(u,v) for u,v in zip(p,p[1:])}
        assert all(len(E & sleeve)==1 for _,E in shores)
    counts["proper cuts"] += len(shores)
    counts["many-band cases"] += len(bands)>2
    counts["internal simple paths"] += len(paths)
    for mode in range(3):
        phi = {v:rng.randint(0,1) for v in T}
        for u,v in G.edges:
            raw = rng.randint(1,8)
            G[u][v]["w"] = (raw,6*raw + 3*((phi[u]+phi[v])%2),3*raw)[mode]
        short = {}
        extra = []
        for i,B in enumerate(bands):
            part = G.subgraph(B)
            short.update(nx.all_pairs_dijkstra_path_length(part,weight="w"))
            extra.extend(2*part[u][v]["w"] for u,v in part.edges)
            for cycle in nx.cycle_basis(part):
                extra.append(sum(part[u][v]["w"] for u,v in zip(cycle,cycle[1:]+cycle[:1])))
        costs,compressed = [],[]
        for route in paths:
            val = sum(G[u][v]["w"] for u,v in zip(route,route[1:]))
            costs.append(val)
            sources = [next(v for v in route if v in B) for B in bands]
            sinks = [next(v for v in reversed(route) if v in B) for B in bands]
            cheap = G[x][sources[0]]["w"] + G[sinks[-1]][y]["w"]
            cheap += sum(short[a][b] for a,b in zip(sources,sinks))
            cheap += sum(G[a][b]["w"] for a,b in zip(sinks,sources[1:]))
            assert cheap <= val
            counts["strict compressions"] += cheap < val
            compressed.append(cheap)
        assert set(compressed) <= set(costs)
        full = gcd(*(u-costs[0] for u in costs))
        reduced = gcd(*extra,*(u-compressed[0] for u in compressed))
        assert full == reduced
        counts["gcd comparisons"] += 1
        counts["nonunit gcds"] += full>1
        assert all(val % full == 0 for val in extra)


for T in nx.graph_atlas_g():
    if 4 <= len(T) <= 6 and nx.node_connectivity(T)>=3:
        for x,y in T.edges:
            verify(T,x,y)
for r in range(2,7):
    T = nx.Graph()
    x,y = 2*r,2*r+1
    T.add_edge(x,y)
    for i in range(r):
        T.add_edge(2*i,2*i+1)
        for j in (0,1):
            T.add_edge(2*i+j, x if not i else 2*(i-1)+j)
            if i+1==r:
                T.add_edge(2*i+j, y)
    assert nx.node_connectivity(T) >= 3
    verify(T,x,y)
for key,val in sorted(counts.items()):
    print(key,val)
print("OK")
