"""Small exact check of physical terminal-path differences. No graph search dependencies."""

from collections import Counter
from functools import reduce
from itertools import combinations, product
from math import gcd
import json


def graph(n, edges, terminals):
    adjacency = [[] for _ in range(n)]
    for eid, (u, v) in enumerate(edges):
        adjacency[u].append((v, eid))
        adjacency[v].append((u, eid))
    paths = []
    start, end = terminals

    def visit(u, seen, route):
        if u == end:
            paths.append(tuple(route))
            return
        for v, eid in adjacency[u]:
            if v not in seen:
                visit(v, seen | {v}, route + [eid])

    visit(start, {start}, [])
    return paths


def check(n, edges, terminals, exhaust=True):
    paths = graph(n, edges, terminals)
    counts = Counter()
    for weights in product((1, 2, 3), repeat=len(edges)) if exhaust else [(1,) * len(edges), (2,) * len(edges)]:
        colors = {0: 0}
        heavy = []
        for _ in range(n):
            for (u, v), w in zip(edges, weights):
                if u in colors:
                    colors.setdefault(v, colors[u] ^ (w % 2))
                if v in colors:
                    colors.setdefault(u, colors[v] ^ (w % 2))
        if any(colors[u] ^ colors[v] != w % 2 for (u, v), w in zip(edges, weights)):
            continue
        for (u, v), w in zip(edges, weights):
            if w == 3:
                merged = {u, v}
                touched = [c for c in heavy if c & merged]
                for c in touched:
                    heavy.remove(c)
                    merged.update(c)
                heavy.append(merged)
        if any(len(c) > 3 for c in heavy):
            continue
        lengths = sorted({sum(weights[i] for i in path) for path in paths})
        difference = reduce(gcd, (v - lengths[0] for v in lengths), 0)
        assert difference in (2, 4), (edges, weights, lengths)
        counts[difference] += 1
    return dict(counts)


if __name__ == '__main__':
    k4 = list(combinations(range(4), 2))
    k33 = [(i, j) for i in range(3) for j in range(3, 6)]
    prism = [(i, (i+1) % 3) for i in range(3)] + [(i+3, (i+1) % 3+3) for i in range(3)] + [(i, i+3) for i in range(3)]
    cube = [(i, i ^ b) for i in range(8) for b in (1, 2, 4) if i < i ^ b]
    cases = [('K4', 4, k4, (0, 1), True), ('K33', 6, k33, (0, 3), True),
             ('prism_cap', 6, prism, (0, 1), True), ('prism_join', 6, prism, (0, 3), True),
             ('cube_uniform_witnesses', 8, cube, (0, 1), False)]
    for name, n, edges, root, exhaust in cases:
        print(json.dumps({'case': name, 'gcd_counts': check(n, [e for e in edges if set(e) != set(root)], root, exhaust)}))
