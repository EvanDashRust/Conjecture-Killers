"""Literal unit-edge calibration for the four-dwell spacing-three lemma."""

from collections import Counter


def graph():
    contacts = (0, 0, 1, 1, 0, 2, 3, 3, 2, 2)
    end = 3 * (len(contacts) - 1)
    tree_offset = end + 1
    neighbors = [set() for _ in range(tree_offset + 4)]

    def add(u, v):
        assert u != v and v not in neighbors[u]
        neighbors[u].add(v)
        neighbors[v].add(u)

    for i in range(end):
        add(i, i + 1)
    for i, u in enumerate(contacts):
        add(3 * i, tree_offset + u)
    for u, v in ((0, 1), (0, 2), (2, 3)):
        add(tree_offset + u, tree_offset + v)
    assert sum(u == v for u, v in zip(contacts, contacts[1:])) == 4
    return neighbors, end


def enumerate_lengths(neighbors, end):
    cycles = Counter()
    paths = Counter()

    def extend(start, seen, last, first, length):
        if start == 0 and last == end:
            paths[length] += 1
        for nxt in neighbors[last]:
            if nxt == start and length >= 2 and first < last:
                cycles[length + 1] += 1
            if nxt > start and not seen & (1 << nxt):
                extend(start, seen | (1 << nxt), nxt, first, length + 1)

    for start, adjacent in enumerate(neighbors):
        for first in adjacent:
            if first > start:
                extend(start, (1 << start) | (1 << first), first, first, 1)
    return cycles, paths


if __name__ == "__main__":
    graph_neighbors, endpoint = graph()
    cycle_counts, path_counts = enumerate_lengths(graph_neighbors, endpoint)
    assert max(path_counts) == endpoint
    assert all(length & (length - 1) for length in cycle_counts)
    print(f"order={len(graph_neighbors)} edges={sum(map(len, graph_neighbors)) // 2}")
    print(f"minimum_degree={min(map(len, graph_neighbors))}")
    print(f"cycles={sum(cycle_counts.values())} lengths={sorted(cycle_counts)}")
    print(f"terminal_paths={sum(path_counts.values())} lengths={sorted(path_counts)}")
