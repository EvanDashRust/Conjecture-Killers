"""Finite physical checks for the two sweeps in bounded_signed_prices.md."""

from collections import Counter
from itertools import combinations, pairwise, permutations
from math import gcd


def power(a):
    return a >= 2 and a & (a - 1) == 0


def ordinary_trees(m):
    """Private unit stars, or two joined stars of degree three."""
    for k in (3, 4):
        for labels in combinations(range(m + 1), k):
            for a in [(0, 1), (0, 2), (0, 3)] if k == 4 else []:
                yield {
                    tuple(sorted((x, y))): 2 + ((i in a) != (j in a))
                    for (i, x), (j, y) in combinations(enumerate(labels), 2)
                }
            yield {pair: 2 for pair in combinations(labels, 2)}


def families(m):
    candidates = []
    for costs in ordinary_trees(m):
        if all(y - x >= p and not power(y - x + p) for (x, y), p in costs.items()):
            labels = sorted({x for pair in costs for x in pair})
            candidates.append((labels, costs))
    return candidates


def insert_network(graph, labels, costs):
    def edge(a, b, p=1):
        graph[a].append((b, p))
        graph[b].append((a, p))

    if len(labels) == 2:
        edge(*labels, costs[tuple(labels)])
        return
    a = len(graph)
    graph.append([])
    if max(costs.values()) > 2:
        graph.append([])
        edge(a, a + 1)
    for x in labels:
        edge(x, a + (costs.get((labels[0], x)) == 3))


def paths(graph, start, end):
    def visit(x, seen, length):
        if x == end:
            yield length
            return
        for y, cost in graph[x]:
            if y not in seen:
                yield from visit(y, seen | {y}, length + cost)

    return set(visit(start, {start}, 0))


def has_dyadic(graph):
    # In the double-price controls parallel weighted edges are allowed;
    # test every newly added edge against all paths in earlier edges.
    prev = [[] for _ in graph]
    for i, nbrs in enumerate(graph):
        for j, p in nbrs:
            if j > i:
                if any(power(t + p) for t in paths(prev, i, j)):
                    return True
                prev[i].append((j, p))
                prev[j].append((i, p))
    return False


def sweep(listing, kset, stats, cut):
    mins = []
    rises = []
    earlier = {}
    for x, y, labels, costs in sorted(listing):
        if earlier and max(labels) > min(earlier):
            w = min(earlier)
            x0, p0 = earlier[w]
            p = costs.get((x, max(labels)), costs.get((-max(labels), -x)))
            assert x0 < x < w < max(labels)
            h = x - x0 + max(labels) - w - p0 - p
            assert h in kset
            rises.append(2 * (w - x))
            stats["strict rises"] += 1
        else:
            mins.append((x, y, labels, costs))
        for z in labels:
            if z > cut:
                earlier[z] = (x, costs.get((x, z), costs.get((-z, -x))))
    assert all(a > b > 0 for a, b in pairwise(rises))
    return mins


def test_cut(m, records, kset, full, stats):
    for cut in range(m):
        crossing = [(l, c) for l, c in records if l[0] <= cut < l[-1]]
        if not crossing:
            continue
        stats["cuts"] += 1
        for listing in permutations(crossing):
            keep = []
            for labels, costs in listing:
                left = [
                    x for x in labels if x <= cut and all(x != u for u, _, _, _ in keep)
                ]
                right = [
                    x for x in labels if x > cut and all(x != v for _, v, _, _ in keep)
                ]
                if left and right:
                    keep.append((left[-1], right[0], labels, costs))
            # The fixed-power two-label test only needs fresh left labels.
            if not full:
                keep = [(x, y, [x, y], d) for (x, y), d in listing]
            first = sweep(keep, kset, stats, cut)
            final = (
                sweep(
                    [(-y, -x, [-u for u in reversed(l)], d) for x, y, l, d in first],
                    kset,
                    stats,
                    -cut - 1,
                )
                if full
                else first
            )
            if full:
                final = [(-y, -x, [-u for u in reversed(l)], d) for x, y, l, d in final]
            for (x, _, l, _), (w, _, r, _) in combinations(sorted(final), 2):
                assert max(a for a in l if a <= cut) <= min(a for a in r if a <= cut)
                assert min(a for a in l if a > cut) >= max(a for a in r if a > cut)
            sides = [{0}, {0}]
            seen = set()
            for _, _, _, costs in final:
                a, b, p = next((x, y, p) for (x, y), p in costs.items() if power(p))
                s = b - a - p
                assert s in kset and s > 0
                if a <= cut < b:
                    assert s not in seen
                    seen.add(s)
                else:
                    side = sides[a > cut]
                    side.update({v + s for v in side})
            for side in sides:
                assert side <= kset
            stats["reversed sweeps" if full else "nested tests"] += len(seen) >= 2


def check(m, candidates, count, full):
    stats = Counter()
    for records in combinations(candidates, count):
        if not full and len({l[0] for l, _ in records}) != count:
            continue
        graph = [[] for _ in range(m + 1)]
        for i in range(m):
            graph[i].append((i + 1, 1))
            graph[i + 1].append((i, 1))
        for labels, costs in records:
            insert_network(graph, labels, costs)
        stats["systems"] += 1
        if has_dyadic(graph):
            continue
        kset = {m - v for v in paths(graph, 0, m)}
        if min(kset) < 0:
            continue
        stats["survivors"] += 1
        if full:
            assert gcd(*kset) <= 8
            for labels, costs in records:
                s = max(y - x - p for (x, y), p in costs.items())
                assert 30 * s >= labels[-1] - labels[0]
        test_cut(m, records, kset, full, stats)
    print(f"m={m}, {count} components, full={full}", dict(stats))


def main():
    for m, r in [(12, 2), (11, 3)]:
        check(m, families(m), r, True)
    m = 10
    weighted = [
        ([x, y], {(x, y): p})
        for x, y in combinations(range(m + 1), 2)
        for p in (2, 4, 8)
        if p < y - x and not power(y - x + p)
    ]
    check(m, weighted, 3, False)


if __name__ == "__main__":
    main()
