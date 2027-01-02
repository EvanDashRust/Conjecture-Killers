"""Small tests of target depth, tails, and real repeated gate accounting."""
from itertools import combinations
from random import Random
from collections import Counter

import networkx as nx


def price(g, a, b):
    if a == b:
        return 0
    return max(len(path)-1 for path in nx.all_simple_paths(g,a,b))


def trial(g, rng, counts):
    # Complementary labels may be arbitrary. Add extra disjoint tails.
    x = min(g)
    pool = set(rng.sample(list(g), rng.randint(1, len(g))))
    d = max(price(g,x,t) for t in pool)
    extra = set(rng.sample(list(g),rng.randrange(len(g)//2+1)))
    for remaining in nx.connected_components(g.subgraph(set(g)-extra)):
        active = pool & remaining
        if not active:
            continue
        entrance = next(v for v in nx.shortest_path(g,x,min(active)) if v in remaining)
        h = g.subgraph(remaining).copy()
        assert all(price(h,entrance,t)<=d for t in active)
        counts["first entrances"] += 1
        levels = nx.single_source_shortest_path_length(h,entrance)
        for b in nx.biconnected_components(h):
            u = min(b,key=levels.get)
            side = h.copy()
            side.remove_node(u)
            region = nx.node_connected_component(side,next(iter(b-{u})))
            if region & active:
                longest = max((len(c) for c in nx.simple_cycles(h.subgraph(b))),default=0)
                assert longest <= 2*d
                counts["relevant blocks"] += 1
        for u in h:
            side = h.copy()
            side.remove_node(u)
            for region in nx.connected_components(side):
                if len(region)<3:
                    continue
                # One of three prescribed targets may leave via u.
                a,b,c = sorted(region)[:3]
                g1 = h.copy()
                g1.add_edges_from([(a,-1),(b,-2),(u,-3)])
                reaches = nx.shortest_path(g1.subgraph(region|{u,-3}), c,-3)
                if not {a,b} & set(reaches):
                    assert len([(v,r) for v in region for r in g1[v] if r in {-1,-2,-3}]) == 2
                    counts["light-side three-target tests"] += 1

def gates(k, d, counts):
    g = nx.Graph()
    x, y, u = 0, 1, 2
    nx.add_path(g,[y,u])
    nx.add_path(g,[x,y])
    # k simultaneously omitted links x-u with the same target.
    interiors = []
    for j in range(k):
        mid = list(range(3+j*d, 3+(j+1)*d))
        nx.add_path(g,[u,*mid,x])
        interiors.append(mid)
    assert price(g,y,x) - (1+d) == 1
    assert price(g.subgraph(set(g)-{x}),y,u) == 1
    assert len(list(nx.connected_components(g.subgraph(set(g)-{x,u,y})))) == k
    counts["parallel gate payments"] += k
    # Each further block meets the old one at its entrance.
    base = len(g)
    for j in range(k):
        j0 = base + 3*j
        nx.add_cycle(g,[u,j0,j0+1,j0+2])
    blocks = list(nx.biconnected_components(g))
    markers = {u,y}
    assert sum(len(b & markers) for b in blocks) <= len(markers)+len(blocks)
    assert len(list(nx.connected_components(g.subgraph(set(g)-{x,u,y})))) == 2*k
    counts["block intersection tests"] += 1


if __name__ == "__main__":
    rng = Random(7198623)
    counts = Counter()
    for graph in nx.graph_atlas_g():
        if len(graph)>1 and nx.is_connected(graph):
            trial(graph,rng,counts)
    for k in range(2,14):
        for d in range(1,8):
            gates(k,d,counts)
    assert len(counts) == 5
    for label in sorted(counts):
        print(label,counts[label])
