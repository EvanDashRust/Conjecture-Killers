"""Local finite controls for individual_price_clearance.md.

Run under Python 3.10+ with assertions. No external libraries.
"""

from collections import Counter
from itertools import pairwise, permutations


def boundary(order, cut, separate, counts):
    n = len(order)
    x1, x2 = n + 1, n + 2
    ends = {0, x1, x2}
    rails = {}

    def key(a, b):
        return (min(a, b), max(a, b))

    def edge(a, b):
        rails[key(a, b)] = 1 + (n + 3 * min(a, b) + 5 * max(a, b)) % 4

    for j in range(n):
        edge(j, j + 1)
    arms = []
    new = n + 3
    for start, seq in [(x1, order[:cut]), (x2, order[cut:])]:
        arm = [start]
        for a in seq:
            if separate and arm[-1] <= n and abs(a - arm[-1]) == 1:
                edge(arm[-1], new)
                arm.append(new)
                new += 1
            edge(arm[-1], a)
            arm.append(a)
        arms.append(arm)
    adj = [[] for _ in range(new)]
    for (x, y), c in rails.items():
        adj[x].append((y, c))
        adj[y].append((x, c))
    core = set()
    bound = 0

    def walk(v, taken, w, path):
        nonlocal bound
        if path and v in ends:
            bound = max(bound, w)
            core.update(path)
            return
        for z, c in adj[v]:
            if z not in taken:
                walk(z, taken | {z}, w + c, path + [key(v, z)])

    for x in ends:
        assert len(adj[x]) == 1
        walk(x, {x}, 0, [])
    q_part = [i for i in range(1, n + 1) if (i - 1, i) in core]
    assert q_part == list(range(1, len(q_part) + 1))
    miss = 0
    for arm in arms:
        z = arm[-1]
        if z > len(q_part):
            miss += 1
            continue
        costs = [key(x, y) for x, y in pairwise(arm)]
        assert all(e in core for e in costs)
        F = (2 * bound + 4) ** 2
        assert sum(rails[e] for e in costs) <= F
        assert sum(rails[i, i + 1] for i in range(z)) <= F
    assert miss <= 1
    counts[miss] += 1


def splice(counts):
    # In order v,y,s,u,r,v. A second pair of arms is not needed.
    for lengths in permutations(range(1, 9)):
        vy, ys, su, ur, rv, uq, r_y, s_y = lengths
        old = [vy, ys, su, ur, rv]
        # Subdivide separately and verify that the resulting walk is simple.
        # One-edge columns also test direct edges to y or a witness edge.
        route = [4]
        for tip, n in [(0, rv), (3, uq), (2, su), (1, s_y), (4, r_y)]:
            route.extend(5 + i + 8 * len(route) for i in range(n - 1))
            route.append(tip)
        assert len(set(route[:-1])) == len(route) - 1
        gain = len(route) - 1 - sum(old)
        deficit = vy + ys + su - uq
        assert gain == -deficit - ur + su + s_y + r_y
        counts["splice"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    counts = Counter()
    for n in range(2, 8):
        for order in permutations(range(1, n + 1)):
            for cut in range(1, n):
                for mode in (False, True):
                    boundary(order, cut, mode, counts)
    assert counts[0] and counts[1]
    splice(counts)
    print("Boundary leaf test; missing zero", counts[0], "missing one", counts[1])
    print("Simple splice and gain identities", counts["splice"])
