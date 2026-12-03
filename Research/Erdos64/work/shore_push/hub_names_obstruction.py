"""Exact test of forgetting hub identities across complete physical pieces."""

import json
from itertools import combinations


def make_graph(keep_matching_label):
    graph = {}

    def add_edge(left, right):
        assert left != right and right not in graph.get(left, ())
        graph.setdefault(left, set()).add(right)
        graph.setdefault(right, set()).add(left)

    for left in range(3):
        for right in range(3):
            matching = (right - left) % 3
            previous = ('left', left)
            for depth in range(1, 12):
                tip = ('site', left, right, depth)
                add_edge(previous, tip)
                hub = ('hub', depth, matching) if keep_matching_label else ('hub', depth)
                add_edge(tip, hub)
                previous = tip
            add_edge(previous, ('right', right))
    return graph


def square_count(graph):
    diagonals = sum(
        len(tuple(combinations(graph[u] & graph[v], 2)))
        for u, v in combinations(graph, 2)
    )
    assert diagonals % 2 == 0
    return diagonals // 2


def check_cycle(graph, sites):
    assert len(set(sites)) == len(sites)
    assert all(b in graph[a] for a, b in zip(sites, sites[1:] + sites[:1]))


def report():
    physical = make_graph(True)
    merged = make_graph(False)
    assert all(len(neighbors) == 3 for neighbors in physical.values())
    square = [('hub', 1), ('site', 0, 0, 1), ('left', 0), ('site', 0, 1, 1)]
    octagon = [('hub', 1, 0), ('site', 0, 0, 1), ('site', 0, 0, 2),
               ('site', 0, 0, 3), ('hub', 3, 0), ('site', 1, 1, 3),
               ('site', 1, 1, 2), ('site', 1, 1, 1)]
    check_cycle(physical, octagon)
    check_cycle(merged, square)
    counts = [square_count(graph) for graph in (physical, merged)]
    assert counts[0] == 0 and counts[1] > 0
    return {
        'physical_order': len(physical),
        'physical_edges': sum(map(len, physical.values())) // 2,
        'physical_square_count': counts[0],
        'merged_order': len(merged),
        'merged_square_count': counts[1],
        'merged_square': square,
        'physical_octagon': octagon,
        'ordinary_transit': 12,
        'switch_modulus': 24,
    }


if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
