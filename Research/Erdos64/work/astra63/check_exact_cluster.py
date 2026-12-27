"""Finite consistency checks for exact_transition_runs and exact_cluster_closure.

The tests below use abstract lengths, rooted trees and small private tripods.
They do not verify any transferred asymptotic estimates or order comparisons.
"""

from functools import lru_cache
from itertools import combinations, product
import heapq


def is_power(value):
    return value > 0 and value & (value - 1) == 0


def test_images():
    checked = 0
    with_pair = 0
    # R > twice the largest arm plus the maximum allowed span of a matched pair.
    R, E = 16, 6
    for length in range(1, 10):
        for word in product((0, 1, 2, 4), repeat=length):
            marked = [(i, p) for i, p in enumerate(word) if p]
            required = []
            used = set()
            for (i, p), (j, q) in combinations(marked, 2):
                if not is_power(p + q + j - i):
                    continue
                if i in used or j in used or j - i > E:
                    break
                required.append((i, j))
                used.update((i, j))
            else:
                images = {i + p for i, p in marked} | {i - p + R for i, p in marked}
                assert 2 * len(marked) - len(required) <= len(images) <= length - 1 + R - 1
                assert all(1 <= k <= length - 1 + R - 1 for k in images)
                checked += 1
                with_pair += bool(required)
    print("Admissible power words", checked, "including", with_pair, "with forced matches")


def test_gaps():
    checked = 0
    for l in range(3, 23):
        for g in range(14):
            for holes in product((0, 1), repeat=max(0, g - 1)):
                if any(a and b for a, b in zip(holes, holes[1:])):
                    continue
                assert l + g - 2 * sum(holes) - (l + 1) // 2 >= 1
                checked += 1
    print("Transition and bridge-gap words", checked)

@lru_cache(None)
def ordered_leaves(n):
    if n == 1:
        return [("",)]
    return [
        tuple("0" + path for path in left) + tuple("1" + path for path in right)
        for i in range(1, n)
        for left in ordered_leaves(i)
        for right in ordered_leaves(n - i)
    ]


@lru_cache(None)
def partitions(n):
    if n == 1:
        return [(0,)]
    return [t + (v,) for t in partitions(n - 1) for v in range(max(t) + 2)]


def test_binary():
    total = valid = 0
    for n in range(1, 8):
        for leaves in ordered_leaves(n):
            # Give leaves terminal lengths bringing them all to the same depth n.
            pairs = [(i, j, next(k for k, (a, b) in enumerate(zip(leaves[i], leaves[j])) if a != b))
                     for i, j in combinations(range(n), 2)]
            for color in partitions(n):
                total += 1
                distances = {}
                for i, j, k in pairs:
                    if color[i] == color[j]:
                        continue
                    pair = tuple(sorted((color[i], color[j])))
                    distance = 2 * (n - k)
                    if distances.setdefault(pair, distance) != distance:
                        break
                else:
                    valid += 1
                    oversized = False
                    for i, j, k in pairs:
                        if color[i] != color[j]:
                            continue
                        under = [c for pos, c in zip(leaves, color) if pos.startswith(leaves[i][:k])]
                        assert set(under) == {color[i]}
                        oversized |= len(under) >= 3
                    if not oversized:
                        assert max(map(color.count, set(color))) <= 2
    print("Ordered binary tree colorings", total, "including", valid, "with rigid distances")

def test_shortest_tree():
    # Affine plane of order three, all choices with 10, 11 or 12 retained triples.
    triples = [tuple(3 * x + (a * x + b) % 3 for x in range(3))
               for a, b in product(range(3), repeat=2)]
    triples.extend(tuple(3 * a + b for b in range(3)) for a in range(3))
    assert len({pair for edge in triples for pair in combinations(edge, 2)}) == 36
    checked = unused = 0
    for count in range(10, 13):
        for family in combinations(range(12), count):
            for largest in family:
                for root in triples[largest]:
                    graph = {u: {} for u in range(21)}
                    for i in family:
                        if i != largest:
                            for v in triples[i]:
                                leg = 1 + (7 * i + 11 * v + 5 * root + largest) % 8
                                graph[v][i+9] = graph[i+9][v] = leg
                    parent = {}
                    dist = {root: 0}
                    queue = [(0, root)]
                    while queue:
                        d, u = heapq.heappop(queue)
                        if dist[u] != d:
                            continue
                        for v, cost in graph[u].items():
                            if d + cost < dist.get(v, float("inf")):
                                dist[v] = d + cost
                                parent[v] = u
                                heapq.heappush(queue, (dist[v], v))
                    assert all(v in dist for v in range(9))
                    paths = {}
                    for v in range(9):
                        route = [v]
                        while route[-1] != root:
                            route.append(parent[route[-1]])
                        paths[v] = route[::-1]
                    touched = {u - 9 for path in paths.values() for u in path if u >= 9}
                    assert touched == {parent[v] - 9 for v in range(9) if v != root}
                    assert len(touched) <= 8
                    left = set(family) - {largest} - touched
                    assert left
                    checked += 1
                    for i in left:
                        unused += 1
                        for u, v in combinations(triples[i], 2):
                            if dist[u] > dist[v]:
                                u, v = v, u
                            length = graph[u][9+i] + graph[v][9+i]
                            assert dist[v] - dist[u] <= length
                            if dist[v] - dist[u] < length:
                                path = paths[u] + [9+i, v]
                                assert len(path) == len(set(path)) and v != root
                                assert 0 < dist[u] + length - dist[v] <= 16
                                break
                        else:
                            raise AssertionError("Three tripod lengths were line distances")
    print("Private tripod systems with selected largest edge and root", checked)
    print("Unused tripod tests", unused)


if __name__ == "__main__":
    assert __debug__
    test_images()
    test_gaps()
    test_binary()
    test_shortest_tree()
