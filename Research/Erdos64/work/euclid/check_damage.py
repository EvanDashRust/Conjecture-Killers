"""Test the loss injection and preservation of whole residual components."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(649316)
c = Counter()


def losses(f, h):
    return {v for v in f if set(h[v])-set(f[v])}


def check(h, f, p, q):
    if not nx.is_connected(f):
        return
    a = f.copy()
    a.add_edge(p, q)
    y = next(B for B in nx.biconnected_components(a) if {p, q} <= B)
    if len(y) < 3:
        return
    z = f.subgraph(y).copy()
    old = losses(f, h)
    lost = losses(z, h)
    off = [set(r) for r in nx.connected_components(f.subgraph(set(f)-y))]
    for branch in off:
        assert len(set(nx.node_boundary(f, branch))) == 1
        assert branch & old
    assert len(lost) <= len(old)
    c["trims"] += 1
    c["new_joints"] += len(lost-old)
    c["branches"] += len(off)
    if len(f) <= 8:
        actual = {v for path in nx.all_simple_paths(f, p, q) for v in path}
        assert actual == y
        c["site_oracles"] += 1
    b = z.copy()
    b.add_edge(p, q)
    b.remove_edge(p, q)
    # First path may be short. Later ears never use the closing edge.
    start = nx.shortest_path(b, p, q)
    used = set(start)
    parts = [start]
    for x in sorted(lost):
        if x in used:
            continue
        g = b.copy()
        goal = object()
        for v in used:
            g.add_edge(v, goal)
        ways = list(nx.node_disjoint_paths(g, x, goal, cutoff=2))
        assert len(ways) == 2
        half = []
        for path in ways:
            k = next(i for i, v in enumerate(path) if v in used)
            half.append(path[:k+1])
        ear = half[0][::-1]+half[1][1:]
        assert ear[0] != ear[-1] and nx.is_simple_path(b, ear)
        assert not used & set(ear[1:-1])
        used.update(ear)
        parts.append(ear[1:-1])
        c["ears"] += 1
    check_block = a.subgraph(used)
    assert nx.is_biconnected(check_block)
    assert sum(map(len, parts)) == len(used) and lost <= used
    for r in nx.connected_components(z.subgraph(y-used)):
        assert nx.node_connected_component(h.subgraph(set(h)-used), min(r)) == r
        assert set(nx.node_boundary(h, r)) <= used
        c["full_residuals"] += 1


for h in nx.graph_atlas_g():
    if len(h) < 3 or len(h) > 6 or not nx.is_biconnected(h):
        continue
    for x in sorted(h):
        f = h.subgraph(set(h)-{x}).copy()
        for p, q in combinations(sorted(f), 2):
            check(h, f, p, q)
for i in range(400):
    n = rng.randrange(7, 23)
    h = nx.cycle_graph(n)
    for a, b in combinations(h, 2):
        if rng.random() < 0.14:
            h.add_edge(a, b)
    f = h.copy()
    for a, b in list(f.edges):
        if rng.random() < 0.2:
            f.remove_edge(a, b)
    sites = max(nx.connected_components(f), key=len)
    if len(sites) >= 3:
        p, q = rng.sample(sorted(sites), 2)
        check(h, f.subgraph(sites).copy(), p, q)
for key in sorted(c):
    print(key, c[key])
assert c["new_joints"] and c["ears"] and c["full_residuals"]
