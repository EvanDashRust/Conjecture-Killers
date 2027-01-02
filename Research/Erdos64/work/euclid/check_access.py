"""Exact enumeration for the access table and charged low-hull tests."""
from itertools import combinations, product
from collections import Counter
from random import Random
import networkx as nx

rng = Random(649323)
stats = Counter()


def paths(g, x, stops, allowed):
    if x in stops:
        yield x, frozenset([x]), 0
        return
    def visit(v, used, dist):
        for w, attr in g[v].items():
            if w in used:
                continue
            nxt = used | {w}
            d = dist+attr.get("weight", 1)
            if w in stops:
                yield w, nxt, d
            elif w in allowed:
                yield from visit(w, nxt, d)
    yield from visit(x, frozenset([x]), 0)


def key(x, y):
    return (min(x, y), max(x, y))


def access(h, labels):
    ends = {0, 1}
    arms = {v: list(paths(h, v, ends, set(h))) for v in labels}
    cost = {}
    for a, b in combinations(sorted(labels), 2):
        cost[a, b] = min(i+j for x, u, i in arms[a] for y, v, j in arms[b]
                         if x != y and u.isdisjoint(v))
    return cost


def approaches(low, x, y, labels, tau, left=None):
    A = paths(low, x, labels, set(low))
    B = list(paths(low, y, labels, set(low)))
    return min((i+j+tau[key(u, v)] for u, p, i in A
                for v, q, j in B if p.isdisjoint(q) and
                (left is None or (u in left) != (v in left))), default=10**6)


def check(h, g, labels):
    tau = access(h, labels)
    delta = max(tau.values())
    # Old labels have their own earlier through-witness threshold, which
    # can be higher than the greatest pair charge. Keep this test explicit.
    old_threshold = max(min(nx.path_weight(h, p, "weight") for p in nx.all_simple_paths(h, 0, 1)
                            if z in p) for z in labels)
    for a, b, c, d in combinations(sorted(labels), 4):
        sums = [tau[a, b]+tau[c, d], tau[a, c]+tau[b, d], tau[a, d]+tau[b, c]]
        assert sums.count(min(sums)) >= 2
        stats["four_point"] += 1
    splits = set()
    for i, j in combinations(sorted(labels), 2):
        mid = {x: tau[key(x, i)]-tau[key(x, j)] for x in labels-{i, j}}
        for cut in set(mid.values()) | {max(mid.values())+1}:
            left = frozenset({i} | {x for x in mid if mid[x] >= cut})
            for x in left:
                for y in labels-left:
                    assert tau[key(x, y)] == tau[key(x, j)]+tau[key(i, y)]-tau[i, j]
            splits.add(left)
            stats["order_splits"] += 1
    u = set(g)-labels
    every = [(x, y, support, cost+tau[x, y]) for x in sorted(labels)
             for y, support, cost in paths_from_label(g, x, labels, u) if x < y]
    for left in sorted(splits, key=lambda x: sorted(x)):
        i, j = min(left), min(labels-left)
        f = {x: tau[key(x, j)] for x in left}
        off = min(f.values())
        f = {x: z-off for x, z in f.items()}
        b = {y: tau[key(i, y)]-f[i] for y in labels-left}
        trans = [p for p in every if (p[0] in left) != (p[1] in left)]
        for a in sorted({p[3] for p in trans} | {delta, old_threshold}):
            smaller = [p for p in trans if p[3] <= a]
            larger = [p for p in trans if p[3] > a]
            if a < delta or not smaller or not larger:
                continue
            v = min(p[3] for p in larger)
            old = set().union(*(p[2] for p in smaller)) | labels
            low = g.subgraph(old)
            if not u-old:
                continue
            stats["hulls"] += 1
            fresh = nx.compose(h, low)
            for comp in nx.connected_components(g.subgraph(u-old)):
                ends = set(nx.node_boundary(g, comp))
                if len(ends) < 2:
                    continue
                both = access(fresh, ends)
                allowed = {}
                for z in ends:
                    if z in labels:
                        allowed[z] = {z in left}
                        continue
                    opts = []
                    for dest, vs, d in paths(low, z, labels, old):
                        for dest2, vs2, d2 in paths(low, z, labels, old):
                            if (dest in left) == (dest2 in left) or vs & vs2 != {z}:
                                continue
                            price = d+d2+tau[key(dest, dest2)]
                            if price <= a:
                                opts.append((dest, d, price))
                    a0 = min(f[x]+d for x, d, val in opts if x in left)
                    b0 = min(b[x]+d for x, d, val in opts if x not in left)
                    allowed[z] = set()
                    if a0+max(b.values()) <= a:
                        allowed[z].add(True)
                    if b0+max(f.values()) <= a:
                        allowed[z].add(False)
                    assert allowed[z]
                    stats["forced_sites"] += int(len(allowed[z]) == 1)
                    for x in (ends & labels):
                        short = min(d for y, vs, d in paths_from_label(g, x, {z}, comp)
                                    if y == z)
                        if short < v-a:
                            colors = f if x in left else b
                            assert all(colors[x]-colors[w] >= v-a-short+d
                                       for w, d, val in opts if w in colors)
                            stats["rises"] += 1
                for c, d in combinations(sorted(ends), 2):
                    raw = approaches(low, c, d, labels, tau)
                    assert both[c, d] <= raw
                    if a >= old_threshold:
                        assert raw <= a
                    elif raw > a:
                        stats["unpaid_old_label"] += 1
                    stats["access_pairs"] += 1
                    fee = approaches(low, c, d, labels, tau, left)
                    if c not in labels and d not in labels:
                        assert fee <= a
                    if any(x != y for x in allowed[c] for y in allowed[d]):
                        assert fee <= a
                        short = min(t for y, vs, t in paths_from_label(g, c, {d}, comp)
                                    if y == d)
                        assert short >= v-a and short+fee >= v
                        stats["crossing_prices"] += 1


def paths_from_label(g, x, labels, ordinary):
    for a, attr in g[x].items():
        if a in ordinary:
            for v, used, d in paths(g, a, labels, ordinary):
                if x not in used:
                    yield v, used | {x}, d+attr.get("weight", 1)


def fixture(mult=1):
    # 2 and 5 have cheap access to 0. 3 and 4 have cheap access to 1.
    h = nx.Graph()
    for x in range(2, 6):
        j = int(x in (3, 4))
        h.add_edge(j, x, weight=mult)
        h.add_edge(1-j, x, weight=7*mult)
    low = nx.Graph()
    for x in range(2, 6):
        low.add_edge(x, 6+int(x >= 4), weight=mult)
    return h, low


for m in (1, 3):
    h, low = fixture(m)
    labels = set(range(2, 6))
    table = access(h, labels)
    assert approaches(low, 6, 7, labels, table) == 4*m
    assert approaches(low, 6, 7, labels, table, {2, 4}) == 10*m
    print("nonadditive", m, "free", 4*m, "color", 10*m)

for _ in range(60):
    h, g = fixture()
    for x, y in h.edges:
        h[x][y]["weight"] = rng.randint(1, 8)
    for a, b in combinations(range(2, 6), 2):
        if rng.random() < .25:
            h.add_edge(a, b, weight=rng.randint(1, 5))
    for u, v in [(6, 8), (8, 9), (9, 7)]:
        g.add_edge(u, v, weight=rng.randint(1, 5))
    for x in range(2, 6):
        if rng.random() < .4:
            g.add_edge(x, rng.randint(6, 9), weight=rng.randint(1, 4))
    check(h, g, set(range(2, 6)))
for x in sorted(stats):
    print(x, stats[x])
assert stats["rises"] and stats["crossing_prices"]
