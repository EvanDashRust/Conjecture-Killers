"""Additional checks for two missing pentagon incidences."""

from collections import Counter, defaultdict
from itertools import combinations

from check_mixed_links import D, F, G, T, add, body, patterns, strong


def two_exposed(n, edges, i, j):
    # Delete the two assigned suspensions. Reduced lengths are measured
    # between original pentagon sockets, with one unit added as usual.
    starts = edges[i][:2]
    ends = edges[j][:2]
    graph = defaultdict(dict)
    for index, (u, v, k) in enumerate(edges):
        if index not in (i, j):
            graph[u][v] = graph[v][u] = (3, 4) if k else (1,)
    for p in range(n):
        for q in range(5):
            u = 5 * p + q
            v = 5 * p + (q + 1) % 5
            graph[u][v] = graph[v][u] = (1,)
    prices = set()

    def dfs(x, seen, s):
        if x in ends:
            prices.update(t + 1 for t in s)
        for y, row in graph[x].items():
            if y not in seen:
                dfs(y, seen | {y}, add(s, row))

    for start in starts:
        dfs(start, {start}, (0,))
    return tuple(sorted(prices))


def main():
    assert __debug__
    groups = [(k, n, e, g) for k, n, e in patterns() if (g := body(n, e)) is not None]
    original = {v for k, n, e, g in groups for v in g.values() if strong(v)}
    double = {v: add(v, T, T) for v in original}
    marks = Counter()
    anchors = Counter()
    for k, n, e, g in groups:
        for i, j in combinations([r for r, s in enumerate(e) if s[-1]], 2):
            u = two_exposed(n, e, i, j)
            if any(set(v) <= set(add(u, T, T)) for v in double.values()):
                marks[k, "strong"] += 1
            else:
                assert k == "C" and len(e) == 2 and u in (D, (2, 3, 4, 5))
                marks[k, "D available"] += 1
        for hole in {x for f in g for x in f}:
            pairs = {f: v for f, v in g.items() if hole not in f and strong(v)}
            if any(x // 5 != y // 5 for x, y in pairs):
                anchors[k, "cross"] += 1
            elif any(
                all(f in pairs for f in combinations(triple, 2))
                for p in range(n)
                for triple in combinations(range(5 * p, 5 * p + 5), 3)
            ):
                anchors[k, "three thin"] += 1
            else:
                assert k == "L" and len(pairs) == 1
                v = next(iter(pairs.values()))
                assert v in (F, G)
                anchors[k, "F" if v == F else "G"] += 1
    print("Two exposed turns", sorted(marks.items()))
    print("Anchor alternatives", sorted(anchors.items()))
    print("All checks passed")


if __name__ == "__main__":
    main()
