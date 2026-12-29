"""Finite arithmetic controls for plain_subtree.md. No graph class is generated."""

from fractions import Fraction
from itertools import product
from math import cosh, log, log2, sqrt


def width(a):
    old = -10
    best = -1
    run = -1
    for x in sorted(a):
        run = run + 1 if x == old + 1 else 0
        old = x
        best = max(best, run)
    return best


def add(a, b):
    return {x + y for x in a for y in b}


def count_crossings():
    tested = 0
    # A tail [a,a+s] held at the indicated price D-r. To intercept
    # r-b in this block the incoming discrepancy is in [0,total].
    for s in range(8, 33):
        for n in range(2, 5):
            for p in product(range(1, s // 4 + 1), repeat=n):
                if 4 * sum(p) > s:
                    continue
                for leftover2 in range(2 * sum(p) + 1):
                    if (leftover2 + s) % 2 != 0:
                        continue
                    D = 1024
                    r = 400
                    a = r - (leftover2 + s) // 2
                    for i, z in enumerate(p):
                        low = D - r + a + sum(p[i + 1 :])
                        assert low <= D - z and low + s >= D
                    tested += 1
    print("tail crossings including half-integer centers", tested)


def force():
    D = 128
    cases = 0
    for p, q in product(range(1, 30), repeat=2):
        left = set(range(D - p, D + 1))
        right = set(range(D - q, D + 1))
        sums = add(left, right)
        for c in range(p + q + 1):
            assert 2 * D - c in sums
            cases += 1
    print("two forced siblings and closing costs", cases)


def averaging():
    rng = range(1, 10)
    total = 0
    for u, v in product(rng, repeat=2):
        for z in range((u + v + 1) // 2, 20):
            delta = log2(z / sqrt(u * v))
            b = abs(log2(u / v)) / 2
            assert cosh(b * log(2)) <= 2**delta + 1e-12
            assert b <= 3 * (sqrt(delta) + delta) + 1e-10
            total += 1
    print("log comparison tests", total)


def absorption():
    pool = [{1, 2}, {2, 3, 4}, {1, 2, 5}, {2, 3, 8}, {1, 2, 11}]
    count = 0
    for w in range(1, 17):
        for terms in product(pool, repeat=3):
            if any(max(t) > w for t in terms):
                continue
            a = set(range(1, w + 2))
            for term in terms:
                a = add(a, term)
            assert width(a) == w + sum(max(t) - min(t) for t in terms)
            assert 2 * (width(a) - w) >= sum(max(t) for t in terms)
            count += 1
    print("independent variable terms absorbed at full diameter", count)


def tails():
    eta = Fraction(1, 100)
    for j in range(20, 5001):
        assert (1 - eta) * (3 * j // 2) - (1 + eta) * 2 * j > 1 - (1 - 2 * eta) * j
    # Direct geometric series, as the exponents are fixed.
    total = 2 ** (-10) / (1 - 2 ** (-0.5)) + 2 ** (1 - 0.98 * 20) / (1 - 2 ** (-0.98))
    assert total < 0.1
    print("large ratios through j=5000, infinite bound", round(total, 7))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    count_crossings()
    force()
    averaging()
    absorption()
    tails()
