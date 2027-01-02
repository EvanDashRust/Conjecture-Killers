"""Maximal powered packing and clean paths missing the blocked sites."""
from itertools import combinations
from collections import Counter
from random import Random
import networkx as nx

rng = Random(649321)
out = Counter()


def pow2(x):
    return x >= 2 and x & (x-1) == 0


def forbidden(f):
    return any(len(c) >= 4 and pow2(len(c)) for c in nx.simple_cycles(f))


def clean(f, marks, block):
    t = f.subgraph(set(f)-set(block))
    for x, y in combinations(sorted(marks-set(block)), 2):
        if any(pow2(len(a)+1) for a in nx.all_simple_paths(t, x, y)):
            return False
    return True


def trial(g, labels):
    sites = set(g)-labels
    if not sites:
        return
    y = g.subgraph(sites)
    candidates = []
    for x, z in combinations(sorted(labels), 2):
        a = g.subgraph(sites | {x, z})
        for path in nx.all_simple_paths(a, x, z):
            if pow2(len(path)-1):
                candidates.append((x, z, path))
    rng.shuffle(candidates)
    j = set()
    selected = {}
    for x, z, p in candidates:
        inside = set(p[1:-1])
        if inside & j:
            continue
        j |= inside
        price = len(p)-1
        guide = selected.setdefault(price, nx.Graph())
        assert not guide.has_edge(x, z)
        guide.add_edge(x, z)
        out["packed"] += 1
    for price, v in selected.items():
        assert not forbidden(v)
        # An explicit degeneracy guard on these samples. In the application
        # this last fact follows from strict numerical comparison.
        assert max(nx.core_number(v).values(), default=0) <= 2
        out["projections"] += 1
    assert all(not j.isdisjoint(p[1:-1]) for x, z, p in candidates)
    marks = {x for x in sites-j if set(g[x]) & labels}
    assert all(len(set(g[x]) & labels) <= 1 for x in sites-j)
    assert clean(y, marks, j)
    if not clean(y, marks, set()):
        out["unsafe_unblock"] += 1
    h = y.subgraph(sites-j).copy()
    fresh = max(g)+1
    h.add_edges_from((v, fresh) for v in marks)
    assert not forbidden(h)
    out["graphs"] += 1
    out["collapsed_feet"] += len(marks)
    out["contacts"] += sum(len(set(g[x]) & labels) for x in sites)


for f in nx.graph_atlas_g():
    if len(f) < 3 or not nx.is_biconnected(f) or forbidden(f):
        continue
    for t in range(1, min(4, len(f))):
        for lab in combinations(f, t):
            trial(f, set(lab))
# Each cycle in the following hosts uses whole three-edge segments.
for n in range(3, 8):
    for _ in range(8):
        f = nx.cycle_graph(n)
        for x, y in combinations(f, 2):
            if rng.randrange(6) == 0:
                f.add_edge(x, y)
        h = nx.Graph()
        for j, (x, y) in enumerate(f.edges):
            nx.add_path(h, [x, n+2*j, n+2*j+1, y])
        for _ in range(5):
            trial(h, set(rng.sample(sorted(h), 5)))

# Test the hypothesis that only two blocked poles, and no interior
# exception, leave all the paths through the poles clean. This fails.
a = nx.cycle_graph(6)
assert clean(a, {1, 2, 4, 5}, {0, 3})
assert not clean(a, {1, 2, 4, 5}, set())
print("six-cycle control", "blocked 0 and 3, all interiors marked")
for x in sorted(out):
    print(x, out[x])
assert out["unsafe_unblock"] and out["packed"]
