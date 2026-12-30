"""Local checks for short_quotient_packing.md and weighted_path_concentration.md.
Standard Python 3.10+, use assertions.
"""

from fractions import Fraction as F
from itertools import product
from random import Random


def thresholds():
    for B in [*range(2, 400), *(1 << i for i in range(3, 102))]:
        g = 10**20 * B**3
        h = 10**10 * B**2
        n = 10**7 * B**2
        assert 400 * (4 * h + 20) * 256 * B * 1000 <= 15 * (g // 2)
        assert 260 * B * 400 * (4 * h + 20) * 4 * 1000 < g
        assert (n // 2) * (g // 2) // (4096 * B) - 1 >= 4 * B * (g // 2)
        r = g // (10**6 * B)
        u = n
        t = g // 2
        upper = u * t // 32 + (u + 2) * t // 128 + 40 * B * t + (2 * u + 22) * B * r
        assert upper < u * t // 8 + 100 * B * t
        assert 9 * t * (u // 2 - 1) > 10 * (u * t // 8 + 100 * B * t)
        D = 10**32 * B**3 * (1 + (B - 1).bit_length())
        assert (4 * h + 20) * 10**10 * 256 * B * 1000 * 2 <= 15 * D
    assert 260 * 400 * 5 * 10**21 * 121 * 1000 < 1 << 118
    assert F(375, 1000) + F(1, 1000) < F(38, 100)
    print("weighted and bare threshold arithmetic passed")


def potentials():
    tested = negative = 0
    for a, b, c in product(range(1, 20), repeat=3):
        w = [a + b - c, a + c - b, b + c - a]
        negative += int(min(w) < 0)
        for i, j, p in [(0, 1, a), (0, 2, b), (1, 2, c)]:
            assert w[i] + w[j] == 2 * p
            tested += 1
    print(
        "local incidence equations",
        tested,
        "tuples with a negative incidence",
        negative,
    )


def parity():
    tested = 0
    for p, q, r, s, u, v, x, y, z in product(range(4), repeat=9):
        # P tips p,q,r,s. Outer arms u,v and terminal transit x.
        # Inner arms to common branch point y,z.
        if q % 2 != r % 2 or y % 2 != z % 2 or (u + p + x + v + s) % 2:
            continue
        outer = s - p + u + x + v
        inner = r - q + y + z
        reroute = outer - (r - q) + y + z
        assert min(outer % 4, inner % 4, reroute % 4) == 0
        tested += 1
    print("auxiliary nested-return residues", tested)


def divide(seq):
    odds = [x for x in seq if x % 2]
    even = [x for x in seq if x % 2 == 0]
    even.extend(a + b for a, b in zip(odds[::2], odds[1::2]))
    return even


def interval(rng):
    for _ in range(500):
        gains = [rng.randint(1, 2) for _ in range(70)]
        big = [rng.randint(1, 32) for _ in range(40)]
        moves = divide(gains) + divide(big)
        attainable = 1
        for p in moves:
            attainable |= attainable << p
        assert attainable == ((1 << (sum(moves) + 2)) - 1) // 3
    print("even-lattice interval checks", 500)


def tree_labels():
    cases = 0
    for n in range(1, 7):
        for word in product(range(n), repeat=max(n - 2, 0)):
            deg = [1 + word.count(i) for i in range(n)] if n > 1 else [0]
            if max(deg) > 3:
                continue
            for contacts in product(*(range(4 - d) for d in deg)):
                ends = [i for i, c in enumerate(contacts) for _ in range(c)]
                lack = sum(3 - c - d for c, d in zip(contacts, deg))
                assert len(ends) + lack == n + 2
                if len(ends) < 2:
                    assert lack >= 2
                else:
                    E = set()
                    for i in range(len(ends)):
                        E.add(tuple(sorted((i, (i + 1) % len(ends)))))
                    for i in range(len(ends)):
                        assert sum(i in e for e in E) == (1 if len(ends) == 2 else 2)
                cases += 1
    print("subcubic tree degree and cyclic contact tests", cases)


if __name__ == "__main__":
    thresholds()
    potentials()
    parity()
    interval(Random(37691))
    tree_labels()
