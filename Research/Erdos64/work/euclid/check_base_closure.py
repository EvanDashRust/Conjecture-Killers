"""Check closure by two independent enumerations and the distance argument."""
from collections import Counter
from itertools import combinations, permutations
from hashlib import sha256
import networkx as nx

import base_closure as fast

# Separate construction. Use two-edge arms in an explicit graph with both hubs.
def base():
    g = nx.cycle_graph(10)
    nx.add_path(g, [0, 10, 11, 8])
    nx.add_path(g, [12, 10])
    nx.add_path(g, [13, 11])
    return g


def admissible(g):
    if set(g[0]) & set(g[9]) or set(g[8]) & set(g[9]):
        return False
    for c in nx.simple_cycles(g):
        if len(c) in (4, 8, 16):
            return False
    for p in nx.all_simple_paths(g, 12, 13):
        n = len(p)-1
        if n == 8 or any(n+r in (4, 8, 16, 32) for r in (3, 6, 12)):
            return False
    return True


def canonical(g):
    n = len(g)
    labels = tuple(range(14, n))
    def code(order):
        f = dict(zip(labels, order))
        return tuple(sorted(tuple(sorted((f.get(u, u), f.get(w, w)))) for u, w in g.edges))
    return min(map(code, permutations(labels)))


def subsets(items, minimum):
    for n in range(minimum, len(items)+1):
        yield from combinations(items, n)


def grow(g, todo):
    # All neighbor sets in the induced graph except the hub edges.
    n = len(g)
    a = sorted(set(g)-{10, 11, 12, 13})
    # If two earlier neighbors are impossible, any superset is impossible.
    allowed = nx.Graph()
    allowed.add_nodes_from(a)
    for x, y in combinations(a, 2):
        h = g.copy()
        nx.add_path(h, [x, n, y])
        if admissible(h):
            allowed.add_edge(x, y)
    for group in nx.enumerate_all_cliques(allowed):
        if len(group) < 2:
            continue
        for extra in subsets([12, 13], 0):
            h = g.copy()
            h.add_edges_from((n, i) for i in group+list(extra))
            if admissible(h):
                assert n < 17
                todo.add(canonical(h))


def inventory():
    g = base()
    options = []
    for i, j in combinations(list(range(10))+[12, 13], 2):
        if g.has_edge(i, j) or {i, j} == {12, 13}:
            continue
        h = g.copy()
        h.add_edge(i, j)
        if admissible(h):
            options.append((i, j))
    def augment(g, idx):
        yield canonical(g)
        for k in range(idx, len(options)):
            h = g.copy()
            h.add_edge(*options[k])
            if admissible(h):
                yield from augment(h, k+1)
    todo = set(augment(g, 0))
    seen = set()
    while todo:
        e = todo.pop()
        if e in seen:
            continue
        seen.add(e)
        grow(nx.Graph(e), todo)
    return seen


def menu(g, x, h):
    return frozenset(len(p)-1 for p in nx.all_simple_paths(g, x, h))


def available(a, b, extra=()):
    p, q = a
    u, w = b
    costs = {i+j for x, y in ((p, u), (q, w)) for i in x for j in y}
    costs |= {i+j+t for x, y in ((p, w), (q, u))
              for i in x for j in y for t in (3, 6, 12)+extra}
    return [d for d in range(1, 27)
            if not any(x+d in (4, 8, 16, 32, 64) for x in costs)]


totals = Counter()
ordered = Counter()
step_counts = Counter()
for h, _ in fast.histories(counts=step_counts):
    ordered[len(h)] += 1
    assert all(x < 10 for x, y in h)
print('ordered histories', sorted(ordered.items()))
print('transitions', sorted(step_counts.items()))
assert ordered == {0: 1, 1: 9, 2: 28, 3: 70}
one = set(fast.shapes())
two = inventory()
assert one == two and len(one) == 192
print('independent lists identical', len(one))
print('inventory sha256', sha256(repr(sorted(one)).encode('ascii')).hexdigest())

menus = set()
profile = Counter()
for e in one:
    g = nx.Graph(e)
    assert admissible(g)
    assert set(g[12]) == {10} and set(g[13]) == {11}
    assert all(set(g[i]) & set(range(10)) for i in range(14, len(g)))
    low = {i for i in g if i < 12 or i >= 14 if g.degree(i) == 2}
    assert len(low) >= 3
    for i in set(g)-set(range(10, 14)):
        menus.add((menu(g, i, 12), menu(g, i, 13)))
    totals[len(g)-14] += 1
    high = {i for i in g if g.degree(i) >= 4} | {12, 13}
    if not g.subgraph(high).size():
        profile[len(low)] += 1
print('base growth', sorted(totals.items()))
print('slack reduced footprint', sorted(profile.items()))

# Componentwise containment suffices for the pair prohibitions.
small = [p for p in menus if not any(q != p and q[0] <= p[0] and q[1] <= p[1]
                                      for q in menus)]
assert len(menus) == 477 and len(small) == 19
print('contact menus and minimal pairs', len(menus), len(small))
g = base()
names = [(menu(g, i, 12), menu(g, i, 13)) for i in range(10)]
assert all(p in small for p in names)
short = set()
for a in small:
    for b in small:
        for d in available(a, b):
            if d <= 20:
                short.add((*sorted((names.index(a), names.index(b))), d))
        assert not any(t <= 20 for t in available(a, b, (7,)))
assert short == {(0, 0, 13), (8, 8, 13), (2, 3, 8), (5, 6, 8)}
for i, j, d in short:
    for x in (i, j):
        assert not set(available(names[x], names[x])) & set(range(2, 2*d+1, 2))
print('short contacts', sorted(short))
print('with spare seven', 'none through twenty')
