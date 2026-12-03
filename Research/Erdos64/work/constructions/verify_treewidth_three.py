"""Check the Erdős–Gyárfás conclusion for graphs of treewidth at most three.

Run with Python 3.10 or later. No external packages or input files.

A state is a finite simple graph with an unordered four-vertex bag. All
vertices outside the bag already have degree at least three. Isolated bag
vertices are placeholders. We retain every state avoiding C4, C8 and C16,
up to isomorphism that preserves the bag setwise.

Starting with one edge in the bag, close under the following operations:
1. A bag vertex of degree at least three can become an interior vertex.
   Its slot in the bag is replaced with a fresh isolated placeholder.
2. Combine two states with disjoint interiors by identifying their bags under
   any bijection. Their boundary edge sets must be disjoint.

These are the usual edge introduction, join and forget operations for a
width-three tree decomposition, padded to bags of size four. An absent
vertex can use an isolated placeholder slot. Every edge can be introduced
once by joining the elementary one-edge state. When a vertex is forgotten
all its incident edges have appeared. The degree test is therefore necessary
for graphs of minimum degree three. Connected states are not assumed.

A state with all nonisolated bag vertices of degree at least three would
provide a counterexample after deleting placeholders. The code checks that
no such state is reachable and that the whole nonempty closure has 82 types.
"""
from collections import deque
from itertools import permutations, product

BAG_SIZE = 4
TARGETS = (4, 8, 16)


def canonical_key(graph):
    """Refine by bag membership and neighborhoods, then resolve every tie."""
    n = len(graph)
    colors = tuple((i < BAG_SIZE, len(row)) for i, row in enumerate(graph))
    while True:
        distinct = sorted(set(colors))
        ids = tuple(distinct.index(c) for c in colors)
        new = tuple((ids[i], tuple(sorted(ids[j] for j in row)))
                    for i, row in enumerate(graph))
        if len(set(new)) == len(distinct):
            break
        colors = new
    cells = [[i for i in range(n) if ids[i] == j] for j in range(len(distinct))]
    best = None
    for parts in product(*(permutations(cell) for cell in cells)):
        order = tuple(i for part in parts for i in part)
        inverse = {old: new for new, old in enumerate(order)}
        bag = tuple(sorted(inverse[i] for i in range(BAG_SIZE)))
        rows = tuple(sum(1 << inverse[v] for v in graph[u]) for u in order)
        candidate = bag, rows
        if best is None or candidate < best:
            best = candidate
    return best


def reorder(graph, first):
    order = tuple(first) + tuple(v for v in range(len(graph)) if v not in first)
    inverse = {v: i for i, v in enumerate(order)}
    return [set(inverse[v] for v in graph[u]) for u in order]


def contains_cycle(graph, length):
    if length > len(graph):
        return False
    for root in range(len(graph)):
        distance = {root: 0}
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                if v >= root and v not in distance:
                    distance[v] = distance[u] + 1
                    queue.append(v)

        def dfs(u, used, steps):
            if steps == length - 1:
                return root in graph[u]
            for v in graph[u]:
                if v > root and not (used >> v) & 1 and distance[v] <= length-steps-1:
                    if dfs(v, used | (1 << v), steps+1):
                        return True
            return False

        if dfs(root, 1 << root, 0):
            return True
    return False


def orientations(graph):
    distinct = {}
    for first in permutations(range(BAG_SIZE)):
        result = reorder(graph, first)
        key = tuple(tuple(sorted(row)) for row in result)
        distinct[key] = result
    return list(distinct.values())


def join(left, right):
    for u in range(BAG_SIZE):
        if any(v < BAG_SIZE and v in right[u] for v in left[u]):
            return None
    n = len(left)
    result = [set(row) for row in left] + [set() for _ in right[BAG_SIZE:]]
    ids = list(range(BAG_SIZE)) + list(range(n, len(result)))
    for u, row in enumerate(right):
        result[ids[u]].update(ids[v] for v in row)
    return result


def main():
    nodes = []
    versions = []
    seen = set()

    def store(graph):
        key = canonical_key(graph)
        if key not in seen:
            seen.add(key)
            bag, bits = key
            rows = [set(j for j in range(len(bits)) if mask >> j & 1) for mask in bits]
            representative = reorder(rows, bag)
            nodes.append(representative)
            versions.append(orientations(representative))

    store([{1}, {0}, set(), set()])
    i = 0
    tested = 0
    while i < len(nodes):
        graph = nodes[i]
        assert all(len(row) >= 3 for row in graph[BAG_SIZE:])
        if all(not row or len(row) >= 3 for row in graph[:BAG_SIZE]):
            raise AssertionError(("finished graph", graph))
        for v in range(BAG_SIZE):
            if len(graph[v]) >= 3:
                bag = list(range(BAG_SIZE))
                bag[v] = len(graph)
                store(reorder(graph + [set()], bag))
        for j in range(i+1):
            for right in versions[j]:
                merged = join(graph, right)
                if merged is not None:
                    tested += 1
                    if not any(contains_cycle(merged, length) for length in TARGETS):
                        store(merged)
        i += 1
    largest = max(map(len, nodes))
    print(f"{len(nodes)} nonempty types; {tested} joins; maximum order {largest}.")
    assert (len(nodes), tested, largest) == (82, 61567, 19)
    return nodes


if __name__ == "__main__":
    main()
