"""Exact finite checks for weighted_stationary_line and packing_interval.
Only small finite graphs are tested. Standard library, Python 3.10+.
"""
from collections import Counter
from itertools import combinations
from random import Random

assert __debug__


def lengths(G, V, u, v):
    todo = [(u, {u})]
    while todo:
        a, used = todo.pop()
        if a == v:
            yield len(used)-1
        else:
            todo.extend((b, used | {b}) for b in (G[a] & V) - used)


def flanks(rng, stats):
    n = rng.randrange(4, 9)
    G = [set() for _ in range(n)]
    parts = []

    def join(x, y):
        G[x].add(y)
        G[y].add(x)

    for i in range(n-1):
        join(i, i+1)
    for _ in range(rng.randrange(1, 4)):
        feet = set(rng.sample(range(n), rng.randrange(2, min(n+1, 5))))
        k = rng.randrange(1, 4)
        first = len(G)
        G.extend(set() for _ in range(k))
        sites = set(range(first, len(G)))
        for i in range(first+1, len(G)):
            join(i, rng.randrange(first, i))
        for x in sorted(feet):
            join(x, rng.randrange(first, len(G)))
        parts.append((feet, sites))
    small = {}
    big = {}
    for i in range(n):
        for j in range(i, n):
            V = set(range(i, j+1))
            for feet, component in parts:
                if feet <= V:
                    V |= component
            costs = list(lengths(G, V, i, j))
            small[i, j] = min(costs)
            big[i, j] = max(costs)
    for a, u, b in combinations(range(n), 3):
        assert small[a,b] <= small[a,u] + small[u,b]
        assert big[a,b] >= big[a,u] + big[u,b]
        stats["concatenations"] += 1
    for feet, U in parts:
        a, b = min(feet), max(feet)
        for i, j in combinations(sorted(feet), 2):
            for p in lengths(G, U | {i,j}, i, j):
                assert big[a,i] + p + big[j,b] <= big[a,b]
                stats["contained-flank comparisons"] += 1


def objective(rng, n, stats):
    # Nonbridge graph. L=3 by the price assignment in this test.
    s = set(range(n))
    G = [set() for _ in s]
    prices = {}
    cycle = rng.randrange(2)
    for x,y in combinations(range(n), 2):
        # A cycle or the union of K_{2,n-2} with a few further edges.
        backbone = ((y == x+1 or (x == 0 and y == n-1)) if cycle else (x <= 1 and y > 1))
        if backbone or rng.randrange(6) == 0:
            G[x].add(y)
            G[y].add(x)
            prices[x,y] = prices[y,x] = rng.randrange(1, 4)
    # Paths on a given mask need only the maximum for that mask.
    paths = {}
    for v in s:
        stack = [(v, 1 << v, 1)]
        while stack:
            x, mask, p = stack.pop()
            paths[mask] = max(paths.get(mask, 0), p)
            for y in G[x]:
                if not mask & (1 << y):
                    stack.append((y, mask | (1 << y), p + prices[x,y]))
    bonus = 600
    for h in (1, 2):
        systems = [(mask, p, 1) for mask,p in paths.items()]
        if h == 2:
            systems.extend((a|b, p+q, 2) for a,p in paths.items()
                           for b,q in paths.items() if a < b and not a & b)
        opt = max(p + bonus*(mask.bit_count()-k) for mask,p,k in systems)
        M = max(mask.bit_count() for mask, p, k in systems)
        stats["nonspanning optima"] += int(M < n)
        for mask,p,k in systems:
            if p + bonus*(mask.bit_count()-k) == opt:
                assert mask.bit_count() >= M/2 - 2*h
                # With this small test order, even one bonus exceeds
                # the total possible physical bill in the whole graph.
                assert mask.bit_count() >= M - h + k
                stats["maximizing supports"] += 1
        stats["packing objectives"] += 1


if __name__ == "__main__":
    rng = Random(646391)
    stats = Counter()
    for _ in range(500):
        flanks(rng, stats)
    for n in range(5, 10):
        for _ in range(12):
            objective(rng, n, stats)
    for key in sorted(stats):
        print(key, stats[key])
    print("PASS finite path checks, no limit assertions")
