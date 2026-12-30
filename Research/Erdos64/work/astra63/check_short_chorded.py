"""Short-cycle classes and physical chord reconstruction. Python 3.10+, NetworkX."""
from collections import Counter
from math import gcd

import networkx as nx

totals = Counter()


def rank(graph):
    return graph.number_of_edges()-len(graph)+nx.number_connected_components(graph)


def edges(c):
    return list(zip(c, c[1:]+c[:1]))


def edge(a, b):
    return min(a, b), max(a, b)


def cycle(graph, c):
    return len(set(c)) == len(c) >= 3 and all(graph.has_edge(*f) for f in edges(c))


def chord(graph, c, u, v, length):
    assert cycle(graph, c) and len(c) <= 3*length
    assert graph.has_edge(u, v) and u in c and v in c
    i, j = sorted([c.index(u), c.index(v)])
    a, b = j-i, len(c)-(j-i)
    assert min(a, b) >= 2
    x = c[i:j+1]
    y = (c[j:]+c[:i+1])[::-1]
    assert x[0] == y[0] and x[-1] == y[-1]
    for t in range(1, a):
        for s in range(1, b):
            paths = [x[:t+1][::-1]+y[1:s+1], x[t:]+y[s:-1][::-1],
                     x[:t+1][::-1]+y[s:][::-1], x[t:]+y[:s+1]]
            prices = [t+s, a+b-t-s, t+1+b-s, a-t+1+s]
            assert [len(p)-1 for p in paths] == prices
            for p in paths:
                assert len(set(p)) == len(p) and nx.is_simple_path(graph, p)
            assert gcd(*(i-prices[0] for i in prices)) in (1, 2)
            if t == a//2:
                assert prices[3]-prices[0] in (1, 2)
            totals["arc choices"] += 1


def extract(graph, c, cycles, limit):
    rim = {edge(*f) for f in edges(c)}
    ears = {}
    for q in cycles:
        for k, a in enumerate(q):
            if a not in c:
                continue
            for sign in (1, -1):
                if edge(a, q[(k-sign) % len(q)]) not in rim:
                    continue
                if edge(a, q[(k+sign) % len(q)]) in rim:
                    continue
                w = [a]
                while True:
                    w.append(q[(k+sign*len(w)) % len(q)])
                    if w[-1] in c:
                        break
                assert w[-1] != w[0]
                ears.setdefault(a, []).append(w)
    assert all(w in ears for w in c)
    for v in c:
        for w in ears[v]:
            if len(w) == 2:
                totals["direct"] += 1
                return chord(graph, c, *w, limit)
    p = min((w for row in ears.values() for w in row),
            key=lambda w: min((c.index(w[0])-c.index(w[-1]))*s % len(c) for s in (1, -1)))
    a = c.index(p[0])
    c = c[a:]+c[:a]
    if c.index(p[-1]) > len(c)//2:
        c = c[:1]+c[1:][::-1]
    j = c.index(p[-1])
    u, v = c[:2]
    if j == 1:
        totals["adjacent"] += 1
        return chord(graph, p+c[2:], u, v, limit)
    q = ears[v][0]
    i = c.index(q[-1])
    assert i > j
    for k, w in enumerate(p):
        if w in q:
            totals["meeting"] += 1
            return chord(graph, p[:k]+q[:q.index(w)+1][::-1]+c[2:], u, v, limit)
    totals["crossing"] += 1
    return chord(graph, p+c[2:j][::-1]+q+c[i+1:], u, v, limit)


def verify(g, cycles, limit):
    totals["split graphs"] += 1
    groups = {v: nx.Graph() for v in g}
    for c in cycles:
        for k, v in enumerate(c):
            groups[v].add_edge(c[k-1], c[(k+1) % len(c)])
    copy = {}
    for v in g:
        for i, comp in enumerate(nx.connected_components(groups[v])):
            for w in comp:
                copy[v, w] = (v, i)
    x = nx.Graph([(copy[a, b], copy[b, a]) for a, b in g.edges if (a, b) in copy])
    assert all(d >= 2 for _, d in x.degree())
    b = sum(d == 2 for _, d in x.degree())
    d = sum(d < 3 for _, d in g.degree())
    assert b <= 2*(rank(g)-rank(x)+nx.number_connected_components(x)
                   -nx.number_connected_components(g)+d)
    rest = g.copy()
    for c in cycles:
        if all(rest.has_edge(*f) for f in edges(c)):
            rest.remove_edge(*min(edges(c)))
    assert rank(g)-rank(rest) <= rank(x) <= rank(g)
    candidates = []
    for w in nx.simple_cycles(x, length_bound=limit):
        c = [v for v, _ in w]
        assert cycle(g, c)
        totals["short lifts"] += 1
        if all(x.degree(a) >= 3 for a in w):
            candidates.append(c)
    assert len(candidates) <= len(cycles)
    if candidates:
        extract(g, max(candidates, key=len), cycles, limit)
    else:
        for comp in nx.connected_components(x):
            y = x.subgraph(comp)
            h = [i for i in y if y.degree(i) > 2]
            assert rank(y) <= len(y)-len(h)+rank(y.subgraph(h))


for graph in nx.graph_atlas_g():
    if len(graph) < 3:
        continue
    cycles = list(nx.simple_cycles(graph))
    for cap in sorted(set((3, 4, 5, len(graph)))):
        verify(graph, [w for w in cycles if len(w) <= cap], cap)
# Include subdivided rim chords to exercise nontrivial external ears.
for n in range(4, 12):
    cycle0 = list(range(n))
    g = nx.cycle_graph(n)
    qs = [cycle0]
    for i in range(n):
        g.add_edges_from(((i, n+i), (n+i, (i+2) % n)))
        qs.append([i, n+i, (i+2) % n, (i+1) % n])
    extract(g, cycle0, qs, n)
    wheel = nx.wheel_graph(n+1)
    extract(wheel, list(range(1, n+1)), list(nx.simple_cycles(wheel)), n+1)
# A selected short witness for each site can use the same off-rim hub.
extract(nx.wheel_graph(5), [1, 2, 3, 4],
        [[1, 0, 3, 2], [2, 0, 4, 3]], 4)
example = nx.cycle_graph(5)
example.add_edges_from([(0, 5), (5, 6), (6, 1), (2, 7), (7, 8), (8, 3),
                        (4, 9), (9, 10), (10, 0)])
extract(example, list(range(5)), list(nx.simple_cycles(example)), 8)
for k, v in sorted(totals.items()):
    print(k, v)
