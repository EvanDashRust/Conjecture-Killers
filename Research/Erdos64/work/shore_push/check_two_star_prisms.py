"""Direct winding and disjointness checks for the two two-site period closures."""

from collections import Counter
from itertools import combinations


def prism(n, twist):
    graph = [set() for _ in range(2 * n)]
    voltage = {}

    def add(u, v, value=0):
        assert u != v and v not in graph[u]
        graph[u].add(v)
        graph[v].add(u)
        voltage[u, v] = value
        voltage[v, u] = -value

    for col in range(n):
        add(2 * col, 2 * col + 1)
        for lane in (0, 1):
            seam = col == n - 1
            target = 2 * ((col + 1) % n) + (lane ^ (twist and seam))
            add(2 * col + lane, target, int(seam))
    return graph, voltage


def cycles(graph, voltage):
    for first in range(len(graph)):
        def visit(v, used, second, total):
            if first in graph[v] and second < v:
                yield used, abs(total + voltage[v, first])
            for nxt in graph[v]:
                if nxt > first and not (used & (1 << nxt)):
                    yield from visit(nxt, used | (1 << nxt), second, total + voltage[v, nxt])

        for second in graph[first]:
            if second > first:
                yield from visit(second, (1 << first) | (1 << second), second, voltage[first, second])


def verify(n, twist):
    graph, voltage = prism(n, twist)
    vertices = set(range(2 * n))
    assert all(len(neighbors) == 3 for neighbors in graph)
    for removed in combinations(vertices, 2):
        allowed = vertices - set(removed)
        frontier = {min(allowed)}
        reached = set()
        while frontier:
            reached.update(frontier)
            frontier = set.union(*(graph[v] for v in frontier)) & (allowed - reached)
        assert reached == allowed

    census = list(cycles(graph, voltage))
    odd = [sites for sites, winding in census if winding % 2]
    assert odd and all(sites.bit_count() >= n for sites in odd)
    assert all(any(not (sites & (1 << v)) for sites in odd) for v in vertices)
    assert any(winding == 2 for _, winding in census) == twist
    assert any(not (a & b) for a, b in combinations(odd, 2)) == (not twist)
    assert all(winding <= 2 for _, winding in census)
    return dict(sorted(Counter(winding for _, winding in census).items()))


if __name__ == "__main__":
    for size in range(4, 10):
        for twisted in (False, True):
            print(size, "twisted" if twisted else "ordinary", verify(size, twisted))
