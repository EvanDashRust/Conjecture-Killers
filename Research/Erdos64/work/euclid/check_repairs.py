"""Literal controls, retaining old degree losses outside the proposed repair."""
import networkx as nx
from collections import Counter
from itertools import combinations

from foot_costs import motif

total = Counter()


def model(n, kind):
    # Use private leaves for an extra incidence at a high site. All full-star
    # hypotheses on the surrounding graph remain expressly untested.
    g = nx.Graph()
    k = 2 if kind == 'double' else 0 if kind == 'plain' else 1
    for i in range(n):
        def u(v):
            return v if v in (12, 13) else 30*i+v
        for a, b in motif(k):
            g.add_edge(u(a), u(b))
        if kind == 'q4':
            nx.add_path(g, [u(4), u(18), u(9)])
        if kind == 'q3':
            nx.add_path(g, [u(3), u(18), u(19), u(20), u(21), 12])
        if kind in ('p', 'c'):
            g.add_edge(u(0 if kind == 'p' else 8), u(18))
        if kind == 'extra':
            g.add_edge(u(9), u(18))
            g.add_edge(u(9), u(19))
    return g


def clear(g):
    # Search rooted at a single copy when all other copies meet only at hubs.
    return not any(len(p) in (4, 8, 16) for p in nx.simple_cycles(g, length_bound=16))


def direct_test(g, e):
    # At insertion of a new edge every new short power must use it.
    a, b = e
    assert not g.has_edge(a, b)
    for p in nx.all_simple_paths(g, a, b, cutoff=15):
        total["old_returns_at_insertion"] += 1
        assert len(p) not in (4, 8, 16), p
    g.add_edge(a, b)


for kind in ('plain', 'double', 'single', 'q4', 'q3', 'extra', 'p', 'c'):
    ref = model(1, kind)
    assert clear(ref)
    r = {len(p)-1 for p in nx.all_simple_paths(ref, 12, 13)}
    assert all(i+j not in (4, 8, 16, 32, 64) for i in r for j in r)
    for t in (6, 8):
        h = model(t+3, kind)
        g = h.copy()
        drops = [10, 11]
        other = []
        if kind in ('plain', 'p', 'c'):
            if kind == 'plain':
                other = [(30*i+8*(i % 2), 30*((i+1) % t)+8*(i % 2)) for i in range(t)]
            else:
                low = 0 if kind == 'c' else 8
                other = [(30*i+low, 30*(i+1)+low) for i in range(0, t, 2)]
        else:
            drops += [0, 8]
            other = [(30*i+7, 30*((i+1) % t)+1) for i in range(t)]
            if kind in ('double', 'q4'):
                other += [(30*i+9, 30*(i+t//2)+9) for i in range(t//2)]
            elif kind in ('q3', 'single'):
                drops += [9]
                other += [(30*i+14, -1) for i in range(t)]
                g.add_node(-1)
        g.remove_nodes_from(30*i+j for i in range(t) for j in drops)
        for e in other:
            direct_test(g, e)
        assert len(g) <= len(h)-t
        for v in g:
            if v in (12, 13, -1):
                assert g.degree(v) >= 3
            else:
                assert g.degree(v) >= min(3, h.degree(v))
        total['repaired_models'] += 1

# Two-leg model forces a C16 in the earlier comparisons. Check every port pair
# at two fixed indices by literal paths, using a third untouched copy.
g = model(3, 'double')
g.remove_nodes_from([10, 11, 40, 41])
for p in [0, 8]:
    for q in [30, 38]:
        prices = {len(pth)-1 for pth in nx.all_simple_paths(g, p, q, cutoff=15)}
        assert {14, 15} <= prices
        total['forced_old_pairs'] += 1
print(dict(sorted(total.items())))
