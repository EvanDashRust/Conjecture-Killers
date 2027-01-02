"""Independent checks of the local coloring and simultaneous tree payment."""
from itertools import combinations, product
from collections import Counter
from random import Random
import networkx as nx

rng = Random(649324)
c = Counter()


def power(x):
    return x >= 4 and x & (x-1) == 0


def valid(g):
    return not any(power(len(a)) for a in nx.simple_cycles(g))


def test(g, labels, colors):
    z = set(g)-set(labels)
    oldlow = {x for x in z if g.degree(x) < 3}
    f = g.subgraph(z)
    k = set(nx.k_core(f, k=2))
    branches = list(nx.connected_components(f.subgraph(z-k)))
    assert all(nx.is_tree(g.subgraph(b)) and nx.cut_size(f, b) <= 1 for b in branches)
    assert len(z-k) <= 60*(len(labels)+len(oldlow))
    c["pruned_sites"] += len(z-k)
    c["inputs"] += 1
    # One direct label at a core bivalent suffices.
    after = [x for x in k if len(set(g[x]) & k) == 2 and not (set(g[x]) & labels)]
    assert len(after) <= 2*(len(labels)+len(oldlow))
    c["charged_after"] += len(after)
    if not z or len(z) < 2 or not nx.is_connected(f):
        return
    # Every vertex of ordinary degree 1 in need of two exterior
    # incidences picks just one pair, of completely arbitrary true degrees.
    j = nx.Graph()
    j.add_nodes_from(labels)
    witnessed = {}
    for v in sorted(z-oldlow):
        if len(set(g[v])-labels) != 1:
            continue
        near = sorted(set(g[v]) & labels)
        assert len(near) >= 2
        if len({colors[i] for i in near}) > 1:
            continue
        a, b = sorted(rng.sample(near, 2))
        assert not j.has_edge(a, b)
        witnessed[a, b] = v
        j.add_edge(a, b)
    assert valid(j)
    # For atlas fixtures degeneracy is checked directly, with no minimum assumed.
    assert max(nx.core_number(j).values(), default=0) <= 2
    order = []
    copy = j.copy()
    while copy:
        v = min(copy, key=lambda v: (copy.degree(v), v))
        assert copy.degree(v) <= 2
        copy.remove_node(v)
        order.append(v)
    col = {}
    for v in order[::-1]:
        col[v] = min({0, 1, 2}-{col[x] for x in j[v] if x in col})
    for v in z-oldlow:
        ext = {(colors[x], col[x]) for x in set(g[v]) & labels}
        assert len(set(g[v])-labels)+len(ext) >= 3
        c["degree_checks"] += 1
    if any(g.degree(x) >= 4 and g.degree(y) >= 4 for x, y in g.edges):
        c["adjacent_high"] += 1
    c["colorings"] += 1


for g in nx.graph_atlas_g():
    if len(g) < 3 or not nx.is_connected(g) or not valid(g):
        continue
    for k in range(1, min(4, len(g)-1)+1):
        for labels in combinations(g, k):
            test(g, set(labels), dict.fromkeys(labels, 0))
for t in range(2, 17):
    # Large simple trees with degree-four ordinary sites next to high labels.
    g = nx.path_graph(t)
    labels = set()
    for v in (0, t-1):
        for i in range(4):
            x = max(g)+1
            labels.add(x)
            g.add_edge(v, x)
            for j in range(4):
                g.add_edge(x, max(g)+1)
                labels.add(max(g))
    for x in range(1, t-1):
        new = max(g)+1
        g.add_edge(x, new)
        labels.add(new)
    test(g, labels, dict.fromkeys(labels, 0))

# The difference constraints can form a triangle. Join its three witness
# sites to a common ordinary center by independent paths. Find a choice of
# lengths for which the graph is dyadic-free. The longer paths can lose degree.
for l in product(range(2, 10), repeat=3):
    g = nx.Graph()
    start = 10
    for i in range(3):
        nx.add_path(g, [i, i+3, (i+1) % 3])
        nx.add_path(g, [3+i]+list(range(start, start+l[i]-1))+[9])
        start += l[i]
    if valid(g):
        break
else:
    raise AssertionError("no triangular fixture")
test(g, {0, 1, 2}, {0: 0, 1: 0, 2: 0})
assert not any(all(bits[i] != bits[(i+1) % 3] for i in range(3)) for bits in product(range(2), repeat=3))
print("triangle constraint, three attachment lengths", l)
for k in sorted(c):
    print(k, c[k])
