"""Physical and arithmetic checks of shared_covered_star.md."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random
import networkx as nx

counts = Counter()
rng = Random(8115)


def passages(graph, inside, x, y):
    return list(nx.all_simple_paths(graph.subgraph(inside | {x, y}), x, y))


def core(graph, inside, mark):
    out = set()
    for x, y in combinations(mark, 2):
        for path in passages(graph, inside, x, y):
            out.update(path[1:-1])
    assert nx.is_connected(graph.subgraph(out))
    for block in nx.connected_components(graph.subgraph(inside-out)):
        assert len(set(nx.node_boundary(graph, block)) & out) == 1
        assert not (set(nx.node_boundary(graph, block)) & mark)
    return out


for trial in range(200):
    n = rng.randrange(4, 10)
    graph = nx.random_labeled_tree(n, seed=rng)
    for _ in range(trial % 3):
        a, b = rng.sample(list(graph), 2)
        graph.add_edge(a, b)
    base = set(graph)
    labels = set(range(n, n+5))
    for x in labels:
        for u in rng.sample(sorted(base), 1+int(rng.random() < .3)):
            graph.add_edge(x, u)
    # Use a star tree of uniform branch lengths D/2, recording real
    # min and max and using the least proper distance to set D.
    prices = {}
    for x, y in combinations(labels, 2):
        prices[x, y] = prices[y, x] = {len(p)-1 for p in passages(graph, base, x, y)}
    D = min(min(lst) for lst in prices.values())
    for k in (2, 3, 4):
        L = set(rng.sample(sorted(labels), k))
        Y = labels-L
        B = max(max(prices[x, y])-D for x, y in combinations(L, 2))
        K = core(graph, base, L)
        for x in Y:
            if any(v in K for v in graph[x]):
                assert 2 >= D-B
        parts = [set(u) for u in nx.connected_components(graph.subgraph(base-K))]
        for U in parts:
            nbrs = set(nx.node_boundary(graph, U))
            if not (nbrs & Y):
                continue
            v, = nbrs & K
            assert nbrs <= Y | {v}
            counts["private components"] += 1
            if len(nbrs & Y) >= 2:
                counts["multiple removed labels"] += 1
            amounts = {}
            for x, y in combinations(nbrs, 2):
                amounts[x, y] = amounts[y, x] = {
                    len(p)-1 for p in passages(graph, U, x, y)
                    if len(p) >= 3
                }
            for x in nbrs & Y:
                assert 2*min(amounts[v, x]) >= D-B
                for y in L:
                    tail = nx.shortest_path(graph.subgraph(K | {y}), v, y)
                    assert {w+len(tail)-1 for w in amounts[v, x]} <= prices[x, y]
                    counts["true continuations"] += 1
            for x in nbrs:
                for a, b in combinations(nbrs-{x}, 2):
                    assert max(amounts[a, b]) <= max(amounts[x, a])+max(amounts[x, b])
                    counts["maximum triangles"] += 1
        if k < 3:
            continue
        seen = set()
        for y in L:
            Ky = core(graph, K, L-{y})
            for A in nx.connected_components(graph.subgraph(K-Ky)):
                nb = set(nx.node_boundary(graph, A))
                if y not in nb or (nb & (L-{y})):
                    continue
                w, = nb & Ky
                assert not A & seen
                seen.update(A)
                amounts = {len(p)-1 for p in passages(graph, set(A), y, w) if len(p) >= 3}
                assert amounts and 2*min(amounts) >= D-B
                assert max(amounts)-min(amounts) <= B
                counts["disjoint branches"] += 1

for a in range(1, 90):
    delta = Fraction(a, 100)
    beta = (1+delta/2)/(3+delta/2)
    assert beta > Fraction(1, 3)
    assert 1+2*beta/(1-beta) == 2+delta/2
    counts["slope boundaries"] += 1

# Exhaustive tests of the combinatorial cover deductions, conditional
# on the physical implication (4) for every two-cover.
for n in range(4, 7):
    names = set(range(n))
    pairs = list(combinations(names, 2))
    for mask in range(1, 1 << len(pairs)):
        edges = {e for j, e in enumerate(pairs) if mask >> j & 1}
        support = set().union(*map(set, edges))
        sparse = len(support) < n
        triangle = len(edges) == 3 and len(support) == 3
        independent_pair = len(edges) == 2 and len(support) == 4
        covers = 0
        excluded = False
        for cover in pairs:
            if any(not (set(e) & set(cover)) for e in edges):
                continue
            covers += 1
            if not any(all(tuple(sorted((x,y))) in edges for y in names-set(cover)) for x in cover):
                excluded = True
        if triangle or independent_pair or (sparse and covers):
            assert excluded
        if triangle:
            counts["excluded triangles"] += 1
        if independent_pair:
            counts["excluded isolated matchings"] += 1
        counts["expensive graphs"] += 1
for name, value in sorted(counts.items()):
    print(name, value)
print("OK")
