"""Check the four-terminal six-rung example using only unit-edge paths."""

from collections import Counter
import json


def build():
    graph = [set() for _ in range(82)]

    def edge(u, v):
        assert u != v and v not in graph[u]
        graph[u].add(v)
        graph[v].add(u)

    for offset in (0, 41):
        for i in range(40):
            edge(offset + i, offset + i + 1)
    for i, j in enumerate((2, 1, 0, 5, 4, 3)):
        edge(8 * i, 41 + 8 * j)
    return graph


def paths(graph, start, stop, blocked=()):
    stack = [(start, (start,), {start} | set(blocked))]
    while stack:
        u, path, seen = stack.pop()
        if u == stop:
            yield path
            continue
        for v in graph[u] - seen:
            stack.append((v, path + (v,), seen | {v}))


def check():
    graph = build()
    cycle_lengths = Counter()
    for u, neighbors in enumerate(graph):
        for v in neighbors:
            if u >= v:
                continue
            # List each cycle from its least site, smaller neighbor first.
            for tail in paths(graph, v, u, range(u)):
                if len(tail) > 2 and v < tail[-2]:
                    cycle_lengths[len(tail)] += 1

    link_lengths = Counter()
    for upper in paths(graph, 0, 40, (41, 81)):
        for lower in paths(graph, 41, 81, upper):
            link_lengths[len(upper) + len(lower) - 2] += 1
    assert set(link_lengths) == {20, 36, 52, 80}
    assert not any(k >= 4 and k & (k - 1) == 0 for k in cycle_lengths)
    assert sum(cycle_lengths.values()) > 0
    return {
        "vertices": len(graph),
        "edges": sum(map(len, graph)) // 2,
        "degrees": dict(sorted(Counter(map(len, graph)).items())),
        "cycles_by_length": dict(sorted(cycle_lengths.items())),
        "straight_linkages_by_total_length": dict(sorted(link_lengths.items())),
    }


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
