"""The extra path test after the second packing, on literal graphs."""
from itertools import combinations
from collections import Counter
from random import Random
import networkx as nx


def power(x):
    return x >= 2 and x & (x-1) == 0


def good(g):
    return not any(power(len(w)) for w in nx.simple_cycles(g))


rng = Random(649325)
counts = Counter()


def test(h, s):
    y = set(h)-s
    paths = []
    for x, z in combinations(sorted(s), 2):
        paths.extend(p for p in nx.all_simple_paths(h.subgraph(y | {x, z}), x, z)
                     if power(len(p)-1))
    rng.shuffle(paths)
    j = set()
    for p in paths:
        if not (j & set(p[1:-1])):
            j.update(p[1:-1])
    if not j:
        return
    second = []
    for x in sorted(j):
        for a in sorted(s):
            g = h.subgraph((y-j) | {x, a})
            for path in nx.all_simple_paths(g, x, a):
                if power(len(path)-1):
                    second.append(path)
    rng.shuffle(second)
    b = set()
    images = {}
    for p in second:
        if b & set(p[1:-1]):
            continue
        b.update(p[1:-1])
        g = images.setdefault(len(p)-1, nx.Graph())
        assert not g.has_edge(p[0], p[-1])
        g.add_edge(p[0], p[-1])
        counts["picked"] += 1
    assert all(b & set(p[1:-1]) for p in second)
    for g in images.values():
        assert good(g) and max(nx.core_number(g).values()) <= 2
        counts["projections"] += 1
    # Each first site, with all other core sites treated as unavailable.
    # This also tests a terminal whose other pole is newly in B.
    residual = y-j-b
    marked = {z for z in residual if set(h[z]) & s}
    for x in j:
        for z in marked:
            for route in nx.all_simple_paths(h.subgraph(residual | {x}), x, z):
                assert not power(len(route))
                counts["blocked_paths"] += 1
    # A second-round site is free in the original distance test.
    marks = {z for z in y-j if set(h[z]) & s}
    for x, z in combinations(sorted(marks), 2):
        for route in nx.all_simple_paths(h.subgraph(y-j), x, z):
            assert not power(len(route)+1)
            if set(route) & b:
                counts["second_free"] += 1
    counts["systems"] += 1
    counts["nonempty_second"] += int(bool(b))
    counts["first_insufficient"] += int(bool(second))


for g in nx.graph_atlas_g():
    if len(g) < 3 or not nx.is_biconnected(g) or not good(g):
        continue
    for t in range(2, min(len(g), 5)):
        for s in combinations(sorted(g), t):
            test(g, set(s))
for n in range(4, 10):
    for _ in range(15):
        g = nx.cycle_graph(n)
        for x, y in combinations(g, 2):
            if rng.randrange(9) == 0:
                g.add_edge(x, y)
        h = nx.Graph()
        for j, (x, y) in enumerate(g.edges):
            nx.add_path(h, [x, n+2*j, n+2*j+1, y])
        for t in (3, 6, 9):
            test(h, set(rng.sample(sorted(h), t)))
for k in sorted(counts):
    print(k, counts[k])
assert counts["first_insufficient"] and counts["blocked_paths"] and counts["second_free"]
