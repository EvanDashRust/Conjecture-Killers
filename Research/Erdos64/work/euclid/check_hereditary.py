"""Finite controls on the degree accounting. No example here is a true minimum."""
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

rng = Random(649338)
counts = Counter()

# Every volume formula when c_i count high representatives assigned i times.
for c0, c1, c2, r in product(range(14), repeat=4):
    c = c0+c1+c2
    if c == 0 or c0+c1 == 0 or c2 > 2*(c0+c1)+(c1 == 0):
        continue
    q = c1+2*c2
    delta = 2*c-q+r
    assert delta == 2*c0+c1+r
    assert c+r <= 3*delta
    counts['assignment_rows'] += 1

# On actual graphs obeying the no-high-high restriction, test the retained
# cubic core and the joint reconstruction by a single forest. We never invoke
# the component deletion assignment on these arbitrary hosts.
def peel(h, x):
    x = h.subgraph(x).copy()
    g = x.copy()
    high = {v for v in h if h.degree(v) >= 4}
    peeled = []
    paid = set()
    while True:
        opts = [v for v in g if v not in high and g.degree(v) <= 2]
        if not opts:
            break
        v = rng.choice(opts)
        if g.degree(v) <= 1:
            paid.add(v)
        else:
            peeled.append(v)
        g.remove_node(v)
    d = 2*len(x)-x.size()
    low = g.subgraph(set(g)-high)
    c = len(set(g) & high)
    q = nx.number_connected_components(low)
    r = low.size()-len(low)+q
    delta = 2*len(g)-g.size()
    assert delta == 2*c-q+r
    assert len(paid) <= d-delta
    for v in low:
        assert set(g[v]) == set(h[v]) and h.degree(v) == 3
    forest = nx.minimum_spanning_tree(low)
    off = {min(i, j) for i, j in low.edges if not forest.has_edge(i, j)}
    assert len(off) <= r
    done = (set(g) & high) | off | paid
    order = list(nx.dfs_postorder_nodes(low.subgraph(set(low)-off)))+peeled[::-1]
    for v in order:
        assert len(set(x[v]) & done) >= 2
        assert len(set(x[v])-done) <= 1
        done.add(v)
    assert done == set(x)
    counts['reconstructions'] += 1
    counts['nonempty_cubic_cores'] += int(bool(low))
    counts['cycle_cuts'] += len(off)


for n in range(6, 30, 2):
    for i in range(12):
        h = nx.random_regular_graph(3, n, seed=rng)
        if i % 3 == 1:
            h.add_edges_from((n, v) for v in rng.sample(range(n), 4))
            for v in list(h[n]):
                w = next(a for a in h[v] if a != n)
                h.remove_edge(v, w)
        elif i % 3 == 2:
            h.remove_node(n-1)
        assert not any(min(h.degree(v), h.degree(u)) >= 4 for u, v in h.edges)
        peel(h, set(h))
        for _ in range(6):
            peel(h, rng.sample(sorted(h), rng.randrange(1, len(h)+1)))

# Terminal strings with birth degrees at most two and one future use.
for _ in range(200):
    n = rng.randint(4, 20)
    g = nx.empty_graph(n)
    free = set()
    incoming = {}
    for v in range(n, n+rng.randrange(4, 40)):
        candidates = range(n) if not free else list(range(n))+sorted(free)
        a, b = rng.sample(candidates, 2)
        incoming[v] = int(a >= n)+int(b >= n)
        g.add_edges_from([(a, v), (b, v)])
        free.difference_update([a, b])
        free.add(v)
    hist = Counter(incoming.values())
    assert hist[0]-hist[2] == len(free)
    strings = list(nx.connected_components(g.subgraph([v for v in incoming if incoming[v] == 1])))
    triples = sum(len(p)//3 for p in strings)
    assert len(strings) <= hist[0]+hist[2]
    assert len(g)-n <= 3*(hist[0]+hist[2])+3*triples
    counts['forests'] += 1
print(dict(sorted(counts.items())))
