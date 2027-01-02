"""Physical arm extraction with many terminals and a common access graph."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

from age_sweep import joint

out = Counter()
rng = Random(649352)


def paths(g,x,y):
    return list(nx.all_simple_paths(g,x,y))


def test(f,z,inc):
    # Poles 0,1. Give all interior lengths their actual numbers of edges.
    labels = {i for i,j in inc}
    s,t = 0,1
    g = nx.compose(f,z)
    g.add_edges_from(inc)
    h = nx.Graph(z)
    h.add_edges_from(inc)
    lowest = min(len(p)-1 for p in paths(f,s,t))
    a = max(min(len(p)-1 for p in paths(f,s,t) if i in p) for i in f)
    tau = {}
    lo = {}
    hi = {}
    for x,y in combinations(sorted(labels),2):
        q = joint(f,x,y,s,t)
        tau[x,y] = tau[y,x] = q
        costs = [len(p)-1 for p in paths(h.subgraph(set(z)|{x,y}),x,y)]
        lo[x,y] = lo[y,x] = min(costs)
        hi[x,y] = hi[y,x] = max(costs)
    m = min(v+tau[e] for e,v in lo.items())
    if m<=a:
        return
    out["owners"] += 1
    for x in labels:
        others = labels-{x}
        leaf = min(m+tau[y,w]-tau[y,x]-tau[x,w] for y,w in combinations(others,2))
        other = max(hi[y,w]+tau[y,w]-m for y,w in combinations(others,2))
        if leaf<=other+2:
            continue
        out["eligible"] += 1
        K = set(others)
        for y,w in combinations(others,2):
            K.update(u for p in paths(h.subgraph(set(z)|{y,w}),y,w) for u in p)
        assert all(v not in h[x] for v in K)
        for v in K:
            assert 2*nx.shortest_path_length(h,x,v) >= leaf-other
        for u in nx.connected_components(h.subgraph(set(z)-K)):
            if x not in nx.node_boundary(h,u):
                continue
            bdy=set(nx.node_boundary(h,u))
            assert len(bdy)==2
            v, = bdy-{x}
            assert v in z
            small=h.subgraph(u|bdy).copy()
            if small.has_edge(x,v):
                small.remove_edge(x,v)
            costs={len(p)-1 for p in paths(small,x,v)}
            assert 2*min(costs) >= leaf-other
            assert max(costs)-min(costs) <= max(hi[x,y]+tau[x,y]-m for y in others)
            out["pieces"] += 1
            for y in others:
                K0 = h.subgraph((K & set(z)) | {y})
                if not nx.has_path(K0,v,y):
                    continue
                extra = nx.shortest_path_length(K0,v,y)
                legal = {len(p)-1 for p in paths(h.subgraph(set(z)|{x,y}),x,y)}
                assert {p+extra for p in costs} <= legal
                out['common_tails'] += 1
                break


for i in range(125):
    f = nx.Graph()
    f.add_edges_from((u,v) for u in (0,1) for v in (2,3,4))
    z = nx.Graph()
    inc = []
    fresh = 11
    for x in [2,3,4]:
        p = list(range(fresh, fresh+rng.randrange(2,9)))
        fresh+=len(p)
        inc.append((x,p[0]))
        nx.add_path(z,p+[10])
        if rng.randrange(2):
            z.add_edges_from([(p[0],fresh),(fresh,p[1])])
            fresh += 1
    test(f,z,inc)
for i in range(70):
    f=nx.path_graph([0,2,3,4,1])
    z=nx.gnp_random_graph(8,.22,seed=rng)
    if nx.is_connected(z):
        z=nx.relabel_nodes(z, {v:v+8 for v in z})
        test(f,z, list(zip((2,3,4),rng.sample(sorted(z),3))))
print(dict(sorted(out.items())))
