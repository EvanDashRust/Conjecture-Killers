"""Finite controls for RenewalGeodesicBypass.md. Uses only the standard library."""

import argparse
from collections import deque
from itertools import combinations
from random import Random


def reach(graph, source, *, forbidden=(), omitted_edge=None, radius=None):
    banned = set(forbidden)
    distance = {source: 0}
    queue = deque([source])
    while queue:
        vertex = queue.popleft()
        if distance[vertex] == radius:
            continue
        for neighbor in graph[vertex]:
            if neighbor in distance or neighbor in banned:
                continue
            if omitted_edge == (vertex, neighbor) or omitted_edge == (neighbor, vertex):
                continue
            distance[neighbor] = distance[vertex] + 1
            queue.append(neighbor)
    return distance


def make_rims(size, permutation):
    graph = [set() for _ in range(2 * size)]
    for i, mate in enumerate(permutation):
        for a, b in [(i, (i + 1) % size),
                     (size + i, size + (i + 1) % size), (i, size + mate)]:
            graph[a].add(b)
            graph[b].add(a)
    return graph


def shortest_bad_matching_edge(graph, size, permutation, bound):
    shortest = bound + 1
    edge = None
    for a, mate in enumerate(permutation):
        b = size + mate
        distance = reach(graph, a, omitted_edge=(a, b), radius=shortest - 2)
        if b in distance:
            shortest = distance[b] + 1
            edge = a, b
    return edge


def donor(bound, seed):
    # There are fewer than 6 * 2^bound sites at distance <= bound from a or b.
    size = 1 << (6 * 2**bound).bit_length()
    permutation = list(range(size))
    Random(seed).shuffle(permutation)
    graph = make_rims(size, permutation)
    changes = 0
    while (edge := shortest_bad_matching_edge(graph, size, permutation, bound)) is not None:
        a, b = edge
        near = reach(graph, a, radius=bound).keys() | reach(graph, b, radius=bound).keys()
        u = next(i for i, mate in enumerate(permutation) if i not in near and size + mate not in near)
        permutation[a], permutation[u] = permutation[u], permutation[a]
        graph = make_rims(size, permutation)
        changes += 1

    # Independent check: balls in the BFS tree test for closing non-tree edges.
    for root in range(len(graph)):
        depth = {root: 0}
        parent = {root: None}
        queue = deque([root])
        while queue:
            vertex = queue.popleft()
            for neighbor in graph[vertex]:
                if neighbor not in depth:
                    depth[neighbor] = depth[vertex] + 1
                    parent[neighbor] = vertex
                    if depth[neighbor] <= bound // 2:
                        queue.append(neighbor)
                elif parent[vertex] != neighbor and parent[neighbor] != vertex:
                    assert depth[vertex] + depth[neighbor] + 1 > bound
    assert all(len(adjacent) == 3 for adjacent in graph)
    rim = list(range(size, 2 * size))
    assert 0 not in rim and all(rim[(i + 1) % size] in graph[v] for i, v in enumerate(rim))
    print(f"donor bound={bound} seed={seed} order={len(graph)} switches={changes} surviving_dyadic={size}")


def torus():
    width, height = 18, 6
    docks = {0, 1, 2}
    graph = []
    for y in range(height):
        for x in range(width):
            shift = int(x in docks)
            mate_y = (y + (1 if (y - shift) % 2 == 0 else -1)) % height
            graph.append({y * width + (x - 1) % width, y * width + (x + 1) % width,
                          mate_y * width + x})
    for a, b in combinations(range(len(graph)), 2):
        source = next(v for v in range(3) if v != a and v != b)
        assert len(reach(graph, source, forbidden=(a, b))) == len(graph) - 2
    i = 10
    distance = reach(graph, i - 1, forbidden=(i, width + i))[i + 1]
    print(f"torus order={len(graph)} deleted_pairs={len(graph) * (len(graph) - 1) // 2} "
          f"test_column={i} bypass={distance}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=6)
    parser.add_argument("--seed", type=int, default=64)
    options = parser.parse_args()
    if options.bound < 3:
        parser.error("--bound must be at least 3")
    torus()
    donor(options.bound, options.seed)
