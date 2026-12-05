"""Independent ear-extension check for 2-connected ordinary poles with b <= 10.

Every real completion of a path through its two high-degree ports extends an
unsatisfied site by an open ear. The selected subgraph with the formal port
edge is 2-connected, so each ear can participate in a physical port path.
This checker bounds its length using the longest disjoint pair of old access
paths, rather than constructing and testing every resulting terminal path.
"""

from functools import lru_cache
from itertools import pairwise


def enumerate_paths(graph, start, end, blocked=0):
    def visit(v, used, length):
        if v == end:
            yield used, length
            return
        for w in graph[v]:
            if not (used | blocked) & (1 << w):
                yield from visit(w, used | (1 << w), length + 1)

    if not blocked & ((1 << start) | (1 << end)):
        yield from visit(start, 1 << start, 0)


def add_path(graph, first, last, length):
    new_graph = [set(neighbors) for neighbors in graph]
    new_graph.extend(set() for _ in range(length - 1))
    route = [first, *range(len(graph), len(new_graph)), last]
    for a, b in pairwise(route):
        new_graph[a].add(b)
        new_graph[b].add(a)
    return tuple(tuple(sorted(neighbors)) for neighbors in new_graph)


def check(maximum):
    initial = tuple(tuple(w for w in (v - 1, v + 1) if 0 <= w <= maximum)
                    for v in range(maximum + 1))
    visits = 0
    max_depth = 0

    @lru_cache(maxsize=None)
    def reject(graph, depth):
        nonlocal visits, max_depth
        visits += 1
        max_depth = max(max_depth, depth)
        deficient = [v for v, neighbors in enumerate(graph)
                     if len(neighbors) < (2 if v in (0, maximum) else 3)]
        if not deficient:
            return False

        @lru_cache(maxsize=None)
        def choices(a, b):
            # Access paths may have length zero if an ear end is a terminal.
            outside = -1
            for left, right in ((a, b), (b, a)):
                for occupied, prefix in enumerate_paths(graph, 0, left):
                    for _, suffix in enumerate_paths(graph, right, maximum, occupied):
                        outside = max(outside, prefix + suffix)
            assert outside >= 0  # follows also from the port-edge 2-connectivity
            old = {length for _, length in enumerate_paths(graph, a, b)}
            low = 2 if b in graph[a] else 1
            return [length for length in range(low, maximum - outside + 1)
                    if all((n := x + length) < 4 or n & (n - 1) for x in old)]

        best = None
        for u in deficient:
            ears = [(u, v, length) for v in range(len(graph)) if u != v
                    for length in choices(min(u, v), max(u, v))]
            if not ears:
                return True
            if best is None or len(ears) < len(best):
                best = ears
        return all(reject(add_path(graph, *ear), depth + 1) for ear in best)

    assert reject(initial, 0)
    return visits, max_depth


if __name__ == '__main__':
    for b in range(2, 11):
        visits, depth = check(b)
        print(f'b={b}  distinct labeled states={visits}  greatest ear depth={depth}  survivors=0')
