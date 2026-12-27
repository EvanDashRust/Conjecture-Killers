"""Exercise the prescribed-pole exit step. Standard library, Python 3.10+.
Uses arbitrary pairs inside a connected open side as targets, so no
hypothesis on the menus of a whole patch enters these checks.
"""
from collections import Counter
from itertools import combinations
from random import Random

from check_high_route import boundary, graph, reach, vertices

assert __debug__


def exits(G, W, T, p, C):
    # Enumerate the first link explicitly. The second is a reachability
    # search with all other boundary sites forbidden internally.
    if T & p:
        pending = [(p, p)]
    else:
        pending = [(1 << j, p | (1 << j))
                   for j in vertices(boundary(G, p) & W)]
    while pending:
        now, used = pending.pop()
        if T & now:
            rem = T & ~now
            assert rem and rem & W
            Y = reach(G, W & ~used, rem)
            if boundary(G, Y) & C:
                return True
        else:
            pending.extend((1 << j, used | (1 << j))
                           for j in vertices(boundary(G, now) & W & ~used))
    return False


def sample(G, W, stats):
    B = boundary(G, W)
    if B.bit_count() < 3 or reach(G, W, W & -W) != W:
        return
    stats["connected sides"] += 1
    for i in vertices(B):
        p = 1 << i
        for a, b in combinations(vertices(W | p), 2):
            T = (1 << a) | (1 << b)
            for q in [0] + [1 << j for j in vertices(B ^ p)]:
                C = B & ~(p | q)
                assert exits(G, W, T, p, C)
                stats["one joint" if not q else "avoiding other pole"] += 1
                stats["prescribed pole a target"] += int(bool(p & T))


def run():
    stats = Counter()
    # Normalized enumeration fixes the open side and tests all labelled
    # graphs. Sample other side sizes in the seeded part.
    n = 6
    E = list(combinations(range(n), 2))
    for mask in range(1 << len(E)):
        G = graph(n, (E[j] for j in vertices(mask)))
        if G is not None:
            sample(G, 7, stats)
    rng = Random(640031)
    for n in (8, 10, 12):
        seen = 0
        while seen < 60:
            G = graph(n, (e for e in combinations(range(n), 2)
                          if rng.randrange(n) < 4))
            if G is not None:
                W = (1 << (n-4)) - 1
                sample(G, W, stats)
                seen += 1
    for key in sorted(stats):
        print(key, stats[key])
    print("PASS prescribed-pole links only")


if __name__ == "__main__":
    run()
