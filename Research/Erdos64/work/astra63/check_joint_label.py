"""Local degree and collection controls for joint_label.md. NetworkX."""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


def tips():
    cases = Counter()
    for g in nx.graph_atlas_g():
        if not 3 <= len(g) <= 6 or not nx.is_connected(g):
            continue
        for x0, w0 in combinations(g, 2):
            for size in (1, 2):
                for joints in combinations(g, size):
                    deg = {v: g.degree(v) + int(v in joints) + int(v in (x0, w0))
                           for v in g}
                    if min(deg.values()) < 3:
                        continue
                    x, w = x0, w0
                    if joints == (x0,):
                        x, w = w, x
                        cases["label changed"] += 1
                    if len(joints) == 2:
                        cases["two incidences at joint"] += 1
                        assert all(deg[v] - int(v in (x, w)) >= 2 for v in g)
                        continue
                    b, = joints
                    assert x != b
                    sites = set(g)
                    z = b
                    if b == w and g.degree(w) == 1:
                        cases["extra leaf"] += 1
                        sites.remove(w)
                        z = next(iter(g[w]))
                        if z == x:
                            cases["one-defect comparison"] += 1
                            assert len(sites) >= 2
                            assert min(len(set(g[v]) & sites) for v in sites-{x}) >= 3
                            continue
                    lows = {v for v in sites if len(set(g[v]) & sites) < 3}
                    assert min(len(set(g[v]) & sites) for v in sites) >= 2
                    assert len(lows - {x, z}) <= 1
                    cases["one incidence at joint"] += 1
    for k, v in sorted(cases.items()):
        print(k, v)


def collection():
    rng = Random(640596)
    for _ in range(30000):
        t = rng.randint(1, 1000)
        total = 0
        while total <= 2*t:
            total += rng.randint(1, 4*t)
        assert 2*t < total <= 6*t
        pow2 = 4
        while pow2 <= total+2:
            assert pow2 <= 16*t
            pow2 *= 2
    print("first overshoot tests", 30000)


tips()
collection()
