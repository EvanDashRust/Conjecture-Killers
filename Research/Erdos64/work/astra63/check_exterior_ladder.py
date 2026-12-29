"""Finite support and integer checks for exterior_ladder.md."""

from itertools import product
from random import Random

RNG = Random(640342)


def edges(path):
    return list(zip(path, path[1:]))


def line(side, start, end):
    step = 1 if end >= start else -1
    return [(side, k) for k in range(start, end + step, step)]


def triple_routes(first, last, i, j, k, side):
    routes = [line(side, first, last)]
    for a, b in ((i, j), (j, k), (i, k)):
        routes.append(line(side, first, a) + line(1 - side, a, b) + line(side, b, last))
    return routes


def price(path, costs):
    return sum(costs[frozenset(e)] for e in edges(path))


def check_triples():
    count = 0
    for _ in range(1000):
        n = RNG.randint(6, 19)
        i, j, k = sorted(RNG.sample(range(1, n - 1), 3))
        costs = {}
        for side in (0, 1):
            for e in edges(line(side, 0, n - 1)):
                costs[frozenset(e)] = RNG.randrange(1, 100)
        for a in range(n):
            costs[frozenset(((0, a), (1, a)))] = RNG.randrange(1, 100)
        for side in (0, 1):
            routes = triple_routes(0, n - 1, i, j, k, side)
            baseline, p, q, r = [price(z, costs) for z in routes]
            assert p + q - r - baseline == 2 * costs[frozenset(((0, j), (1, j)))]
            other = [(1 - side, 0), (2, 10), (2, 11), (2, 12), (1 - side, n - 1)]
            for path in routes:
                assert len(path) == len(set(path))
                cycle = path + other[::-1]
                assert len(set(cycle)) == len(cycle)
                assert cycle[0][1] == cycle[-1][1] == 0
                count += 1
    return count


def check_blocks():
    count = 0
    for n in range(1, 6):
        variants = [
            triple_routes(5 * i, 5 * i + 4, 5 * i + 1, 5 * i + 2, 5 * i + 3, 0)
            for i in range(n)
        ]
        for paths in product(*variants):
            chain = [x for path in paths for x in path]
            assert len(chain) == len(set(chain))
            for a, b in zip(chain, chain[1:]):
                assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
            count += 1
    return count


def check_relay():
    # Build an even circuit of distinct target paths, one source ladder per link.
    tests = 0
    for _ in range(600):
        n = 2 * RNG.randint(2, 7)
        w = 8 * RNG.randint(2, 16)
        width = w // 8
        z = width * RNG.randint(5, 1000)
        bit = RNG.randrange(2)
        total = set()
        walk = []
        low = 0
        # Each source landing has its own incidence and coordinate.
        land = [RNG.sample(range(width + 1), 2) for _ in range(n)]
        for i in range(n):
            here = land[i][1]
            there = land[(i + 1) % n][0]
            starts = [x for x in range(z, z + width) if (x + here + there) % 2 == bit]
            base = RNG.choice(starts)
            extra = abs(there - land[(i + 1) % n][1])
            low += base + extra
            step = range(base, base + w + 1, 2)
            if not total:
                total = {x + extra for x in step}
            else:
                total = {a + x + extra for a in total for x in step}
            # A physical support model with a separate private ladder for each edge.
            walk.append(("target", i, here))
            chosen = RNG.choice(triple_routes(0, 8, 2, 4, 6, RNG.randrange(2)))
            walk.extend(("ladder", i, x) for x in chosen)
            last = land[(i + 1) % n][1]
            walk.extend(("target", (i + 1) % n, x) for x in range(there, last, 1 if last > there else -1))
        assert len(walk) == len(set(walk))
        assert low % 2 == 0
        assert set(range(n * (z + w // 4), n * (z + w) + 1, 2)) <= total
        tests += 1
    return tests


def check_three_sums():
    # Coincident near powers for any neighboring two sums force the third conflict.
    t = 0
    for u in range(1, 5):
        values = [
            x for x in range(100 * u, 1000 * u)
            if any(abs(x - (1 << k)) <= 3 * u for k in range(15))
        ]
        allowed = set(values)
        adj = {x: [y for y in values if x + y in allowed] for x in values}
        for x in values:
            for y in adj[x]:
                for z in adj[y]:
                    assert x + y + z not in allowed
                    t += 1
    return t


def balance():
    tested = 0
    for width in (16, 32, 48):
        for z in range(0, 256, width // 8):
            k = 4 + (8 * (z + width) + width - 1) // width
            k += k % 2
            for d in range(1, 60):
                bottom = d * k * (z + width // 4)
                last = bottom
                for i in range(k, 2 * k + 1, 2):
                    assert d * i * (z + width // 4) <= last
                    last = d * i * (z + width)
                assert bottom >= 4 and (1 << (bottom - 1).bit_length()) <= last
                tested += 1
    return tested


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("actual bypass closures", check_triples())
    print("disjoint triple combinations", check_blocks())
    print("physical relay layouts with arithmetic progression tests", check_relay())
    print("three-sum conflicts", check_three_sums())
    print("uniform even clique ranges", balance())
    print("OK")
