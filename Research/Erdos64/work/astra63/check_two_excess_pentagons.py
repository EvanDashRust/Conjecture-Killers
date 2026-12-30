"""Independent finite checks for the direct-core matching and chain cuts.
Run beside check_five_socket_orientation.py with Python 3.10+.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random

from check_five_socket_orientation import adj, logical_paths, physical_paths


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m ^= b


def connected(g):
    mask = 1
    while True:
        old = mask
        for i in bits(mask):
            mask |= g[i]
        if old == mask:
            return mask.bit_count() == len(g)


def permitted(g):
    # No induced nonempty subgraph with total deficit at most one.
    for y in range(len(g)):
        mask = (1 << len(g)) - 1
        while True:
            z = sum(
                1 << i for i in bits(mask) if (mask & g[i]).bit_count() >= 3 - (i == y)
            )
            if not z:
                break
            if z == mask:
                return False
            mask = z
    return True


def matching(g):
    targets = sum(1 << i for i, v in enumerate(g) if v.bit_count() >= 3)

    @lru_cache(None)
    def solve(mask):
        if not targets & mask:
            return True
        i = next(bits(targets & mask))
        return any(solve(mask ^ (1 << i) ^ (1 << j)) for j in bits(g[i] & mask))

    return solve


def examine(n, edges, counts):
    g = [0] * n
    for u, v in edges:
        g[u] |= 1 << v
        g[v] |= 1 << u
    degrees = [x.bit_count() for x in g]
    if min(degrees) < 2 or max(degrees) > 5:
        return
    total = sum(max(0, d - 3) for d in degrees)
    if total > 3 or not connected(g) or not permitted(g):
        return
    counts[total] += 1
    full = (1 << n) - 1
    if total <= 1:
        dp = matching(g)
        assert dp(full)
        for i, d in enumerate(degrees):
            if d == 2:
                assert dp(full ^ (1 << i))
    else:
        for i, d in enumerate(degrees):
            if d < 4 or (total == 3 and d < max(degrees)):
                continue
            outcomes = []
            for j in bits(g[i]):
                if degrees[j] > 3:
                    continue
                f = g[:]
                f[i] ^= 1 << j
                f[j] ^= 1 << i
                outcomes.append(matching(f)(full ^ (1 << j)))
            assert outcomes and any(outcomes)
            if total == 2:
                assert all(outcomes)
            if not all(outcomes):
                counts["bad neighbor choices at three"] += 1


def graph_tests():
    counts = Counter()
    for n in range(3, 7):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            examine(n, [edges[i] for i in bits(mask)], counts)
    print("labelled 3..6 eligible examples by excess", dict(counts))
    rng = Random(513004)
    counts = Counter()
    for n in range(7, 19):
        # Cores with an n-cycle, and general sparse graphs
        ring = [(i, i + 1) for i in range(n - 1)] + [(0, n - 1)]
        E = list(combinations(range(n), 2))
        other = [e for e in E if e not in ring]
        for _ in range(500):
            ex = rng.randint(1, n // 2 + 2)
            examine(n, ring + rng.sample(other, ex), counts)
            examine(n, rng.sample(E, n + ex), counts)
    print("seeded 7..18 eligible examples by excess", dict(counts))


def guard_tests():
    counts = Counter()
    for i, j in combinations([1, 2, 3, 4], 2):
        for pair in [(-1, 1), (1, -1), (0, 0), (-1, 0), (0, -1), (-1, -1)]:
            if sum(pair) < 0 and not adj(i, j):
                continue
            if sum(pair) == -2 and {i, j} not in ({1, 2}, {3, 4}):
                continue
            charges = {a: 1 for a in range(1, 5)}
            charges[i], charges[j] = pair
            for a, b in combinations(charges, 2):
                path = next(logical_paths("edge", a, b))
                q = len(path)
                ds = [p - 2 * q for p, _ in physical_paths(a, b)]
                assert min(ds) <= 0 and max(ds) >= -charges[a] - charges[b]
                assert max(ds) - min(ds) <= 3
                counts["single"] += 1
                c, d = sorted(set(charges) - {a, b})
                path2 = next(logical_paths("edge", c, d))
                if path & path2:
                    continue
                vals = {
                    p + w - 4
                    for (p, x), (w, y) in product(
                        physical_paths(a, b), physical_paths(c, d)
                    )
                    if not x & y
                }
                assert vals == {0} and sum(charges.values()) >= 0
                counts["double"] += 1
    print("charge checks", dict(counts))


if __name__ == "__main__":
    graph_tests()
    guard_tests()
