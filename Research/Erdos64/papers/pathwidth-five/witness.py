"""A sharpness witness for the pathwidth-five case of Erdős problem 64.

Run with Python 3.9 or later. No packages or input files are required.
This checks the lower bound on the optimal cutoff. The universal upper
bound is established separately by verify.py and proof.bin.

Graph from EvanDashRust/Conjecture-Killers, revision
c777f0696de3a74cf68abf2c30322f4db5f01f59, in
Research/Erdos64/work/astra63/partial3_sharp_42.json.
The vertex ordering and direct path-decomposition check are supplied here.
"""

from collections import Counter, deque
from functools import lru_cache

EDGES = (
    (0, 1), (0, 9), (0, 10), (1, 4), (1, 40), (2, 5), (2, 9),
    (2, 15), (3, 5), (3, 6), (3, 10), (4, 11), (4, 12), (5, 6),
    (6, 8), (7, 11), (7, 13), (7, 17), (8, 13), (8, 14), (9, 10),
    (11, 12), (12, 14), (13, 14), (15, 18), (15, 19), (16, 17), (16, 18),
    (16, 20), (17, 18), (19, 20), (19, 22), (20, 41), (21, 22), (21, 30),
    (21, 31), (22, 25), (23, 26), (23, 30), (23, 36), (24, 26), (24, 27),
    (24, 31), (25, 32), (25, 33), (26, 27), (27, 29), (28, 32), (28, 34),
    (28, 38), (29, 34), (29, 35), (30, 31), (32, 33), (33, 35), (34, 35),
    (36, 39), (36, 40), (37, 38), (37, 39), (37, 41), (38, 39), (40, 41),
)

ORDER = (
    0, 9, 10, 1, 2, 3, 5, 6, 4, 11, 12, 8, 13, 14, 7, 15, 17, 18, 16,
    19, 20, 40, 41, 22, 21, 30, 23, 31, 24, 26, 27, 36, 37, 39, 38,
    25, 32, 28, 29, 33, 34, 35,
)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def adjacency():
    neighbors = [set() for _ in range(42)]
    for u, v in EDGES:
        check(0 <= u < v < 42 and v not in neighbors[u], "Invalid edge")
        neighbors[u].add(v)
        neighbors[v].add(u)
    check(all(len(row) == 3 for row in neighbors), "Graph must be cubic")
    return neighbors


def eccentricity(adj, source):
    dist = {source: 0}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    check(len(dist) == len(adj), "Disconnected graph")
    return max(dist.values())


def check_bags(adj):
    """Use the current vertex and the external neighbors of each prefix."""
    check(sorted(ORDER) == list(range(len(adj))), "Invalid order")
    bags, prefix, boundary = [], set(), set()
    for v in ORDER:
        prefix.add(v)
        boundary = (boundary | adj[v]) - prefix
        bags.append(boundary | {v})
    for u, v in EDGES:
        check(any(u in b and v in b for b in bags), "Uncovered edge")
    for v in ORDER:
        occurrences = [i for i, b in enumerate(bags) if v in b]
        check(bool(occurrences), "Missing vertex")
        check(len(occurrences) == occurrences[-1] - occurrences[0] + 1,
              "Nonconsecutive bags")
    return max(map(len, bags)) - 1


def has_width_at_most_four(adj):
    """Exhaust vertex orders with at most four external neighbors per prefix.

    For the converse, order vertices by their last bag in a decomposition.
    After each prefix, every remaining neighbor of that prefix must occupy
    the last bag of the vertex just removed. The bag has at most four other
    vertices. Thus testing all such prefixes suffices. Feasibility of a
    continuation depends only on the set of vertices already processed.
    """
    vertices = frozenset(range(len(adj)))

    @lru_cache(maxsize=None)
    def search(prefix):
        if prefix == vertices:
            return True
        boundary = set().union(*(adj[u] for u in prefix)) - prefix
        for v in vertices - prefix:
            if len((boundary | adj[v]) - prefix - {v}) <= 4:
                if search(prefix | {v}):
                    return True
        return False

    return search(frozenset())


def cycle_counts(adj):
    """Enumerate simple cycles up to length 16, allowing chords.

    Choose the least vertex as start and the lesser of its two neighbors
    on the cycle as the first step. This counts each undirected cycle once.
    Continue after finding a closure, since a longer cycle may have a chord.
    """
    count = Counter()

    def visit(path):
        start, end = path[0], path[-1]
        if len(path) in (4, 8, 16) and start in adj[end] and path[1] < end:
            count[len(path)] += 1
        if len(path) < 16:
            for nxt in adj[end]:
                if nxt > start and nxt not in path:
                    visit(path + (nxt,))

    for u in range(len(adj)):
        visit((u,))
    return tuple(count[k] for k in (4, 8, 16))


def main():
    adj = adjacency()
    diameter = max(eccentricity(adj, u) for u in range(len(adj)))
    check(diameter == 10, "Unexpected diameter")
    check(check_bags(adj) == 5, "Expected a width-five decomposition")
    check(not has_width_at_most_four(adj), "Found a narrower decomposition")
    check(cycle_counts(adj) == (0, 0, 259), "Unexpected cycle counts")
    print("42 vertices, 63 edges, cubic, connected, diameter 10")
    print("Pathwidth exactly 5. The largest bag has 6 vertices.")
    print("Simple cycles of lengths 4, 8, 16 respectively: 0, 0, 259")
    print("The shortest power-of-two cycle has length 16.")


if __name__ == "__main__":
    main()
