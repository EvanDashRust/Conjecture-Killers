"""Local checks for clustered_power_projection.md.
Python 3.10+, no external libraries. All assertions enabled.
"""

from fractions import Fraction
from itertools import product
from math import gcd


def degree_check():
    n = 0
    for B in range(2, 6):
        for m in range(1, 6):
            for weights in product(range(1, B + 1), repeat=m):
                q = 1
                while 2 * q <= sum(weights):
                    q *= 2
                if q <= B:
                    continue
                p = Fraction(B, q)
                # Condition on retaining the first active bin completely.
                mean = Fraction(0)
                probability = Fraction(0)
                for chosen in product((False, True), repeat=m - 1):
                    trial = p ** sum(chosen) * (1 - p) ** (m - 1 - sum(chosen))
                    total = weights[0] + sum(
                        w for w, ok in zip(weights[1:], chosen) if ok
                    )
                    mean += total * trial
                    if total <= 8 * B:
                        probability += trial
                assert mean == weights[0] + p * (sum(weights) - weights[0])
                assert mean <= 3 * B and probability >= Fraction(1, 2)
                n += 1
    return n


def local_check():
    total = ties = 0
    for T in range(4, 17):
        for x0, x1 in product(range(8), repeat=2):
            if abs(x0 - x1) >= T // 4:
                continue
            for d0, d1 in product(range(T, T + 5), repeat=2):
                y0 = x0 + d0
                y1 = x1 + d1
                if y0 == y1:
                    continue
                assert min(y0, y1) > max(x0, x1)
                for W in range(2, 15):
                    if (x0 - x1) % W or (d0 - d1) % W:
                        continue
                    assert abs(x1 - x0) % W == 0
                    for mark in range(-12, x0):
                        if (mark - d0 - x0) % W:
                            continue
                        # Last turn x0 to an earlier saved y, here mark.
                        assert (x0 - mark + d0) % W == 0
                    total += 1
                    ties += int(x0 == x1)
    assert total > ties > 0
    return total, ties


def residues():
    total = 0
    for W in range(2, 81):
        u = W
        while u % 2 == 0:
            u //= 2
        for p in range(1, 129):
            if gcd(p, u) > 1:
                continue
            for start in range(u):
                assert any((start + 2 * j * p - 1) % u == 0 for j in range(u))
                total += 1
    return total


def budgets():
    # Powers of z in units of 0.001. Loss exponents are relative to B.
    h = -1000
    m = h + 4
    W0 = 14
    tau = h + 990
    t0 = h + 650
    pi = -250
    chain = 120
    U = 5
    assert m + chain < tau - 6 * W0
    assert -1000 + chain < -500
    assert 6 * W0 - 500 < tau
    assert t0 - pi < tau - 6 * W0
    assert m - t0 + 6 * W0 + U < h + 997
    assert 6 * W0 + max(t0 - pi, -250) < h + 997
    assert U + m - 2 * t0 < 0
    survivors = h + 997 - chain - U - 4 * W0
    assert survivors > pi + W0
    return survivors


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print("Degree conditioning", degree_check())
    print("Whole turns, repeated first sites", *local_check())
    print("Odd residue corrections", residues())
    print("Final edge exponent in thousandths", budgets())
