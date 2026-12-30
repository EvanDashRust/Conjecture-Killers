"""Finite tests of the repeated power-tripod argument.
No forcing theorem or asymptotic constant is checked by enumeration.
"""
from itertools import product
from random import Random


def segment(rail, a, b):
    sign = 1 if a <= b else -1
    return [(rail, i) for i in range(a, b + sign, sign)]


def check_layouts():
    count = 0
    for xf, xg, xk, yk, zf, zg in product(range(1, 4), range(4, 7),
                                         range(15, 18), range(12, 14),
                                         range(15, 17), range(18, 20)):
        def X(a, b):
            return segment("X", a, b)

        def Y(a, b):
            return segment("Y", a, b)

        def join(record, p):
            return [(record, j) for j in range(1, p)]

        F, G, K = join("f", 4), join("g", 5), join("k", 6)
        reference = None
        for xj, yj, pj in product(range(7, 15), range(2, 12), range(2, 6)):
            J = join("j", pj)
            paths1 = (X(0, xf) + F + Y(zf, 20), Y(0, yj) + J + X(xj, 20))
            paths2 = (X(0, xf) + F + Y(zf, yk) + K + X(xk, 20),
                      Y(0, yj) + J + X(xj, xg) + G + Y(zg, 20))
            for a, b in (paths1, paths2):
                assert len(a)+len(b) == len(set(a+b))
            first = sum(map(len, paths1)) - 2
            second = sum(map(len, paths2)) - 2
            constants = first+xj-yj-pj, second-xj-yj-pj
            if reference is None:
                reference = constants
            assert constants == reference
            count += 1
    return count


def check_ranks():
    rng = Random(101230)
    large, small = 0, 0
    for _ in range(5000):
        n = rng.randint(2, 220)
        k = rng.randint(2, 2*n+1)
        coords = []
        for i in range(n):
            coords.extend(rng.sample(range(k), 2))
        for i in range(2):
            order = sorted(range(2*n), key=lambda a: (coords[a], -a))
            ranks = [None] * (2*n)
            for j, x in enumerate(order):
                ranks[x] = j
            d = max(abs(j-x) for x, j in enumerate(ranks))
            assert max(abs(ranks[k]-ranks[k+1]) for k in range(0, 2*n, 2)) <= 2*d+1
            if max(j-x for x, j in enumerate(ranks)) == d:
                break
            coords = [-x for x in reversed(coords)]
        if d < 16:
            small += 1
            continue
        large += 1
        a = next(x for x, j in enumerate(ranks) if j-x == d)
        choices = [x for x, j in enumerate(ranks) if x > a and j < a+d]
        assert len(choices) >= d
        kept = {a//2} | {x//2 for x in choices[:d]}
        rows = [r for r in kept if r != a//2]
        assert 2*len(rows) >= d-1
        groups = [0, 0, 0]
        for r in rows:
            u, v = sorted(coords[2*r:2*r+2])
            assert r > a//2 and u <= coords[a]
            groups[0 if coords[a] in (u,v) else 1 if v < coords[a] else 2] += 1
        assert 10*max(groups) >= d
        ks = [x for r in kept for x in (2*r, 2*r+1)]
        assert all(a-1 <= x <= a+2*d+1 for x in ks)
        assert all(a-d-1 <= ranks[x] <= a+3*d+1 for x in ks)
        lo = min(coords[x] for x in ks)
        hi = max(coords[x] for x in ks)
        assert all(coords[x] < lo for x in range(max(0, a-8*d-12)))
        assert all(coords[x] > hi for x in range(a+8*d+13, 2*n))
    return small, large


if __name__ == "__main__":
    print("four_rung_linkages", check_layouts())
    print("small_large_displacements", *check_ranks())
