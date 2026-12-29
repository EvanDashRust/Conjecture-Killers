"""Finite arithmetic controls for unrestricted_reserve.md.

These test the estimates on already certified forests, not their graph hypotheses.
"""
from fractions import Fraction
from itertools import combinations, product
from math import ceil
from random import Random


def stop_checks():
    rng = Random(20261229)
    counts = [0] * 4
    for _ in range(2400):
        K = rng.randrange(3, 40)
        m = rng.randrange(4, 11)
        f = rng.randrange(1, K + 1)
        h = b = kids = leaves = 0
        phase = 0
        while f and f < m * K and h < K:
            if not phase and rng.randrange(100) == 0:
                phase = 1
            if phase:
                f -= 1
                leaves += 1
            elif rng.randrange(3) == 0:
                k = rng.randrange(2, 1 + (K**2 if rng.randrange(12) == 0 else 6))
                f += k - 1
                kids += k
                b += 1
            else:
                h += 1
            assert b <= m * K and leaves < m * K and h <= K
            if f < m * K:
                assert b + leaves + h <= (2 * m + 1) * K
                assert kids <= 2 * m * K
            if rng.randrange(150) == 0:
                break
        counts[(0 if f == 0 else 1 if f >= m * K else 2 if h >= K else 3)] += 1
    assert min(counts) > 0
    print("Stopping counts by exhaustion, frontier, variable or early cost", counts)


def window_check():
    n = 0
    for K, m, C0 in product(range(3, 131), range(4, 65), (10, 13, 1024)):
        J = K * C0
        W = 100 * (m + 1) * K * J
        assert W - (4 * m + 3) * K - (4 * m + 2) * K * J >= K * J
        n += 1
    print("Window estimates", n)


def reserve_check():
    n = 0
    for a, b in product(range(1, 65), repeat=2):
        g = Fraction(min(a, b), max(a, b))
        m = ceil(4 / g)
        assert g * (1 - Fraction(1, m)) - Fraction(1, m) >= g / 2
        n += 1
    print("Margin estimates", n)


def gap_check():
    n = 0
    for K in range(3, 8):
        menus = [A for r in (2, 3, 4)
                 for A in combinations(range(1, 11), r)
                 if max(y - x for x, y in zip(A, A[1:])) <= K]
        for A in menus:
            for B in menus[::11]:
                S = {a + b + t for a in A for b in B for t in range(K + 1)}
                assert len(S) == A[-1] + B[-1] + K - A[0] - B[0] + 1
                n += 1
    print("Full interval additions across gap menus", n)


if __name__ == "__main__":
    stop_checks()
    window_check()
    reserve_check()
    gap_check()
