"""Finite checks of the return-core step of bypass_core.md.
Python 3.10+ with assertions enabled.
"""

from itertools import combinations, permutations
from collections import Counter


def verify(n, order, cuts, separate, stats):
    q = len(cuts) + 1
    breaks = (0, *cuts, n)
    edges = {}

    def add(u, v):
        a, b = sorted((u, v))
        edges[a, b] = 1 + (3 * a + 7 * b + n) % 5

    for i in range(n - 1):
        add(i, i + 1)
    arms = []
    next_vertex = n + q
    for i in range(q):
        arm = [n + i]
        for v in order[breaks[i] : breaks[i + 1]]:
            if separate and arm[-1] < n and abs(v - arm[-1]) == 1:
                add(arm[-1], next_vertex)
                arm.append(next_vertex)
                next_vertex += 1
            add(arm[-1], v)
            arm.append(v)
        arms.append(arm)
    adj = [[] for _ in range(next_vertex)]
    for (a, b), cost in edges.items():
        adj[a].append((b, cost))
        adj[b].append((a, cost))
    ends = set(range(n, n + q))
    assert all(len(adj[x]) == 1 for x in ends)
    core = set()
    vertices = set()
    upper = 0

    def paths(x, path, score):
        nonlocal upper
        if x in ends and len(path) > 1:
            vertices.update(path)
            core.update(tuple(sorted((a, b))) for a, b in zip(path, path[1:]))
            upper = max(upper, score)
            return
        for y, cost in adj[x]:
            if y not in path:
                paths(y, path + [y], score + cost)

    for x in ends:
        paths(x, [x], 0)
    portion = sorted(vertices & set(range(n)))
    assert portion == list(range(portion[0], portion[-1] + 1))
    missing = 0
    for arm in arms:
        if arm[-1] not in vertices:
            missing += 1
            continue
        path = [tuple(sorted((a, b))) for a, b in zip(arm, arm[1:])]
        assert all(e in core for e in path)
        assert max(edges[e] for e in path) <= upper
        assert sum(edges[e] for e in path) <= (2 * upper + 4) ** 2
    assert missing <= 2
    stats[q, missing] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    counts = Counter()
    for n in range(3, 7):
        for q in range(3, min(n, 4) + 1):
            for cuts in combinations(range(1, n), q - 1):
                for order in permutations(range(n)):
                    for mode in (False, True):
                        verify(n, order, cuts, mode, counts)
    print("Total ordered arm systems", sum(counts.values()))
    print("Arm count, missing last hits, cases")
    for key, v in sorted(counts.items()):
        print(*key, v)
    assert counts[3, 2] and counts[4, 2]
