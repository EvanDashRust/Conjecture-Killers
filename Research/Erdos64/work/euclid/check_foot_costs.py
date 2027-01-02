"""Independent finite verification of the short-return comparison."""
from collections import Counter
from itertools import combinations, product
import networkx as nx
import foot_costs as f

counts = Counter()
powers = (4, 8, 16, 32, 64)


def build(k):
    g = nx.cycle_graph(10)
    nx.add_path(g, [0, 10, 11, 8])
    nx.add_path(g, [12, 10])
    nx.add_path(g, [13, 11])
    nx.add_path(g, [9, 14, 15, 12])
    if k == 2:
        nx.add_path(g, [9, 16, 17, 13])
    return g


def lengths(g, a, b):
    return {len(p)-1 for p in nx.all_simple_paths(g, a, b)}


r = {3, 6, 7, 12, 14, 15}
for k in (1, 2):
    g = build(k)
    assert lengths(g, 12, 13) == r
    assert not any(len(c) in powers for c in nx.simple_cycles(g))
    assert all(a+b not in powers for a in r for b in r)
    # At an added arc first enumerate all traversals with one dummy in it.
    # The old legs of a crossing must be disjoint in this enumeration.
    for a, b in combinations(sorted(set(g)-{10, 11}), 2):
        if (a, b) == (12, 13):
            continue
        alt = lengths(g, a, b)
        h = g.copy()
        nx.add_path(h, [a, 30, b])
        changes = {len(p)-3 for p in nx.all_simple_paths(h, 12, 13) if 30 in p}
        for d in range(1, 16):
            new = r | {t+d for t in changes}
            both = new if d <= 8 or {a, b}.isdisjoint({12, 13}) else r
            ok = not (d == 1 and 1 in alt or d == 2 and (a, b) in ((0, 9), (8, 9))
                      or any(t+d in powers for t in alt)
                      or any(t+w in powers for t in new for w in both))
            assert ok == (d in f.table(k)[a, b])
            counts['arc_tests'] += 1
            counts['permitted'] += ok
assert f.table(1)[3, 9] == (13, 14)
h = build(1)
nx.add_path(h, [4, 16, 9])
nx.add_path(h, [3, 17, 18, 19, 20, 12])
assert nx.is_simple_path(h, [12, 20, 19, 18, 17, 3, 2, 1, 0, 9, 16, 4, 5, 6, 7, 8, 11, 13])

# Verify the route-sum implementation with an independent simple-path routine.
def row(k, removed, saturated, ban, start, end, cap, required):
    omit = ((9, 13, 3),) if k == 1 else ()
    costs = f.expand(k, removed, saturated, omit+ban)
    out = f.options(costs, start, [end], cap)[end]
    h = nx.Graph()
    h.add_nodes_from(set(costs)-({12, 13}-{end}))
    for a, b in build(k).edges:
        if a in h and b in h:
            h.add_edge(a, b, lengths={1})
    for (a, b), ds in f.table(k).items():
        if a in saturated or b in saturated or a not in h or b not in h:
            continue
        for d in ds:
            if (a, b, d) not in omit+ban and d <= cap:
                if not h.has_edge(a, b):
                    h.add_edge(a, b, lengths=set())
                h[a][b]['lengths'].add(d)
    possible = set()
    for path in nx.all_simple_paths(h, start, end, cutoff=cap):
        a = {0}
        for x, y in zip(path, path[1:]):
            a = {c+d for c in a for d in h[x][y]['lengths'] if c+d <= cap}
            if not a:
                break
        possible |= a
    assert out == sorted(possible), (out, possible)
    assert set(out) <= set(required), (start, end, out, required)
    counts['route_rows'] += 1


for z in (0, 8):
    row(1, [10, 11], [z, 9], (), z, 12, 11, [4, 8, 10])
    row(1, [10, 11], [z, 9], (), z, 13, 11, [])

for k in (1, 2):
    for ban in ([((3, 12, 5),), ((4, 9, 2),)] if k == 1 else [()]):
        for i in (1, 7):
            ev = k == 2 or ban[0][0] == 3
            for h in (12, 13):
                row(k, [0, 8, 10, 11], [0, 8], ban, i, h, 8, [8] if ev else [7])
                row(k, [0, 8, 10, 11], [0, 8], ban, 9, h, 12, [3, 11])
            row(k, [0, 8, 10, 11], [0, 8], ban, i, 9, 4, [])
        row(k, [0, 8, 10, 11], [0, 8], ban, 1, 7, 5, [])

for h in (12, 13):
    row(1, [0, 8, 9, 10, 11], [0, 8, 9], (), 14, h, 12,
        [2, 10] if h == 12 else [10])
    for i in (1, 7):
        row(1, [0, 8, 9, 10, 11], [0, 8, 9], (), i, h, 8, [7])
row(1, [0, 8, 9, 10, 11], [0, 8, 9], (), 1, 7, 5, [])
for i in (1, 7):
    row(1, [0, 8, 9, 10, 11], [0, 8, 9], (), i, 14, 7, [])

# The two direct hub legs suffice for these short cross-path checks.
for kind, left, right, link in (('port', [4, 8, 10], [], 1),
                               ('foot', [3, 11], [3, 11], 1),
                               ('spare', [2, 10], [10], 2)):
    vals = set()
    for x, y in product((0, 1), repeat=2):
        for a, b in product((left, right)[x], (left, right)[y]):
            for cost in ([0] if x == y else [z for z in range(3, 17) if z != 9]):
                vals.add(a+b+cost)
                assert a+b+cost+link not in (4, 8, 16)
                counts['gap_tests'] += 1
    if kind == 'foot':
        assert min(vals) == 6 and not ({7, 8} & vals)

# Direct first-exit tables when neither three-edge foot leg is available.
for h in (2, 3):
    ok = {t for t in range(5, 9)
          if t+h not in powers and t+5-h != 8 and t+5-h+6 not in powers}
    assert ok <= ({8} if h == 2 else {7})
print(dict(sorted(counts.items())))
