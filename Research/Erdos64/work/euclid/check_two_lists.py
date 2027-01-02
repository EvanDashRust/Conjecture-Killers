"""Direct and crossing cases, prescribed populations and planted red supports."""
from collections import Counter
from random import Random
import networkx as nx
from two_lists import split_lists

rng = Random(649312)
count = Counter()


def test(g, red, blue, initial=None):
    out = split_lists(g, red, blue, initial)
    x, y = out["ends"]
    a, b = set(out["red"]), set(out["blue"])
    assert not a & b and not {x, y} & (a | b)
    assert 16384*sum(red.get(v, 0) for v in a) >= sum(red.values())
    assert 32*sum(blue.get(v, 0) for v in b) >= sum(blue.values())
    count[out["case"]] += 1
    paths = []
    for allowed, weights in ((a, red), (b, blue)):
        f = g.subgraph(allowed | {x, y}).copy()
        goal = object()
        f.add_edges_from([(x, goal), (y, goal)])
        # An actual fan through a specified positive-weight vertex.
        v = rng.choice(sorted(j for j in allowed if weights.get(j, 0)))
        legs = list(nx.node_disjoint_paths(f, v, goal, cutoff=2))
        assert len(legs) == 2
        if legs[0][-2] != x:
            legs.reverse()
        walk = legs[0][-2::-1]+legs[1][1:-1]
        assert v in walk and walk[0] == x and walk[-1] == y
        paths.append(walk)
    c = paths[0]+paths[1][-2:0:-1]
    assert nx.is_simple_path(g, c) and g.has_edge(c[-1], c[0])
    count["cycles"] += 1


n = 2050
ring = nx.cycle_graph(n)
red = {v: 1 for v in ring}
init = {"ends": (0, n//2), "left": list(range(1, n//2)), "right": list(range(n//2+1, n))}
test(ring, red, {v: 1 for v in init["left"]})
test(ring, red, {v: 1 for v in init["right"]}, init)
test(ring, red, {v: 1 for v in init["left"]}, init)
for j in range(5):
    g = ring.copy()
    blue = {v: 1+(v % 3) for v in range(n, n+50)}
    for v in blue:
        a = rng.choice(init["left"]) if j else 600
        b = rng.choice(init["right"])
        nx.add_path(g, [a, v, b])
    if j in [1, 2]:
        # Force the st order to extend a shorter route via one open ear.
        g.add_edge(1, n//2-1)
    if j == 3:
        nx.add_path(g, list(blue))
    if j == 4:
        # A nonzero amount of both populations can coincide at one site.
        blue[0] = 2
        blue[385] = 3
    test(g, red, blue, init)

# Allow a very small first support and grow many branches in its suffix.
h = nx.Graph()
a = list(range(2, 64))
b = list(range(64, 2100))
nx.add_path(h, [0]+a+[1])
nx.add_path(h, [0]+b+[1])
for i in range(3, 62, 6):
    h.add_edge(i, i+4)
red = {v: 1 for v in a+b}
for r in range(8):
    g = h.copy()
    blue = {}
    for k in range(30):
        v = 2100+k
        nx.add_path(g, [rng.choice(a), v, rng.choice(b)])
        blue[v] = 1
    test(g, red, blue, {"ends": (0, 1), "left": a, "right": b})
assert count["opposite"] >= 10
for key in sorted(count):
    print(key, count[key])
