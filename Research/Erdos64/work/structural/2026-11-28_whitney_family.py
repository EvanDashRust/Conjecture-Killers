"""Check a nonuniform polygon substitution before and after series permutation."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'parity'))
from whitney_defects import minimum


def build(order, optimized):
    graph = [set() for _ in range(order)]

    def vertex():
        graph.append(set())
        return len(graph) - 1

    def edge(a, b):
        assert a != b and b not in graph[a]
        graph[a].add(b)
        graph[b].add(a)

    for left, right in combinations(range(order), 2):
        x, y = vertex(), vertex()
        if optimized:
            edge(left, x)
            ports = (x, y)
            edge(y, right)
        else:
            edge(left, x)
            edge(x, y)
            ports = (y, right)
        u, v = ports
        edge(u, v)
        path = (u, vertex(), vertex(), vertex(), v)
        for a, b in zip(path, path[1:]):
            edge(a, b)
    return graph


def cycle_histogram(graph):
    hist = Counter()

    def visit(root, v, used, length):
        if length >= 3 and root in graph[v]:
            hist[length] += 1
        for w in graph[v]:
            if w > root and w not in used:
                visit(root, w, used | {w}, length + 1)

    for root in range(len(graph)):
        visit(root, root, {root}, 1)
    assert all(count % 2 == 0 for count in hist.values())
    return {length: count // 2 for length, count in sorted(hist.items())}


if __name__ == '__main__':
    for n in range(4, 7):
        before = build(n, False)
        after = build(n, True)
        deficiencies = []
        optima = []
        for graph in (before, after):
            adj = [sum(1 << v for v in row) for row in graph]
            deficiencies.append(sum(len(row) == 2 for row in graph))
            optima.append(minimum(adj)[0])
        hs = cycle_histogram(before)
        assert hs == cycle_histogram(after)
        assert all(q & (q - 1) for q in hs)
        m = n * (n - 1) // 2
        assert deficiencies == [4*m, 3*m] and optima == [3*m]*2
        print(n, len(after), deficiencies, optima, hs)
