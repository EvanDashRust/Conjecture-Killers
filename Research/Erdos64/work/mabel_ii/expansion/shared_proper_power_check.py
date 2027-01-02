"""Finite checks of shared_proper_power.md. No large-price oracle."""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import comb
from random import Random
import networkx as nx

counts = Counter()
rng = Random(26394)


def closest(left, right, distance):
    return min((distance[x][y], x, y) for x in left for y in right)


def lens(inputs, outputs, d, graph, dist, marks):
    for x in inputs:
        for y in outputs:
            if dist[x][y] != d:
                continue
            legal = {z for z in graph if dist[x][z] < d and dist[y][z] < d}
            assert legal.isdisjoint(marks)
            assert nx.shortest_path_length(graph.subgraph(legal | {x, y}), x, y) == d
            counts["protected pairs"] += 1


def check(graph):
    blocks = [set(b) for b in nx.biconnected_components(graph)]
    tree = nx.Graph()
    for i, block in enumerate(blocks, 1):
        tree.add_edges_from((-i, v) for v in block)
    assert nx.is_tree(tree)
    d = dict(nx.all_pairs_shortest_path_length(graph))
    td = dict(nx.all_pairs_shortest_path_length(tree))
    for x, y in graph.edges:
        assert any(x in b and y in b for b in blocks)
    masks = product(range(3), repeat=len(graph)) if len(graph) <= 5 else (
        [rng.randrange(3) for _ in graph] for _ in range(8)
    )
    for colors in masks:
        left = {v for v in graph if colors[v] == 1}
        right = {v for v in graph if colors[v] == 2}
        if not left or not right:
            continue
        marks = left | right
        minimum = closest(left, right, d)[0]
        assert minimum == min(nx.shortest_path_length(
            graph.subgraph((set(graph) - marks) | {x, y}), x, y
        ) for x in left for y in right if d[x][y] == minimum)
        mixed = [b for b in blocks if (left & b) and (right & b)]
        if mixed:
            counts["mixed cuts"] += 1
            for b in mixed:
                val = closest(left & b, right & b, d)[0]
                assert val >= minimum
                lens(left & b, right & b, val, graph.subgraph(b), d, marks)
            continue
        counts["pure-end cuts"] += 1
        span = closest(left, right, td)[0]
        for x in left:
            for y in right:
                if td[x][y] != span:
                    continue
                route = nx.shortest_path(tree, x, y)
                first, last = blocks[-route[1]-1], blocks[-route[-2]-1]
                u, v = route[2], route[-3]
                assert not marks.intersection({u, v})
                mid = {u, v}
                for b in route[3:-2:2]:
                    mid.update(blocks[-b-1])
                assert mid.isdisjoint(marks)
                assert first & mid == {u} and last & mid == {v}
                assert first & last == ({u} if u == v else set())
                dl, a, _ = closest(first & left, {u}, d)
                dr, b, _ = closest(last & right, {v}, d)
                lens(first & left, {u}, dl, graph.subgraph(first), d, marks)
                lens(last & right, {v}, dr, graph.subgraph(last), d, marks)
                assert d[a][b] == dl + d[u][v] + dr >= minimum
                counts["common joints" if u == v else "middle chains"] += 1
    counts["graphs"] += 1


for g in nx.graph_atlas_g():
    if 2 <= len(g) <= 6 and nx.is_connected(g):
        check(g)
for _ in range(100):
    tree = nx.random_labeled_tree(12, seed=rng)
    for _ in range(2):
        u, v = rng.sample(list(tree), 2)
        tree.add_edge(u, v)
    check(tree)

for m in list(range(1, 80)) + [128, 256, 517, 1024]:
    total = Fraction()
    for j in range(25):
        p = Fraction(1, 1 << j)
        total += sum(comb(m, k)*p**k*(1-p)**(m-k) for k in (1, 2) if k <= m)
    assert total < 4
    counts["dyadic low sums"] += 1

for _ in range(240):
    # A repeated shared label never allows another test before first hit.
    pool = set(range(4))
    marks = set(pool)
    union = nx.Graph()
    tests = {}
    for i in range(3):
        start = 4 + 4*i
        marks.add(start)
        test = nx.path_graph(list(range(start, start+4)))
        for y in rng.sample(sorted(pool), rng.randrange(1, 5)):
            for hit in rng.sample(range(start+1, start+4), rng.randrange(1, 4)):
                test.add_edge(y, hit)
        tests[start] = test
        union.add_edges_from(test.edges)
    for start, test in tests.items():
        for y in pool & set(test):
            full = union.subgraph((set(union) - marks) | {start, y})
            own = test.subgraph((set(test) - marks) | {start, y})
            full_paths = {tuple(p) for p in nx.all_simple_paths(full, start, y)}
            assert full_paths == {tuple(p) for p in nx.all_simple_paths(own, start, y)}
            counts["private first-hit paths"] += len(full_paths)
assert min(counts.values()) > 0
for name, val in sorted(counts.items()):
    print(name, val)
print("OK")
