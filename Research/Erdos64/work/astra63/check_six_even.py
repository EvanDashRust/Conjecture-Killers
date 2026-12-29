"""Exact necessary high-degree lists for the six-even maximum cut."""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod


def r(d):
    return d + 1 + (d % 2 == 0)


def ell(d):
    return d + d % 2


def strength(d):
    return F(2) if d == 4 else F(d * (d // 2), d // 2 + d - 1)


def candidates(n, delta):
    return [
        a
        for a in combinations_with_replacement(range(4, 10), n)
        if sum(d - d % 2 for d in a[-2:]) <= 10 + delta
    ]


def upper(A, B, z):
    ratio = 16 * prod(F(r(d), 4) for d in A) / prod(F(ell(d), 4) for d in B)
    return ratio - 1 - z - sum(x % 2 == 0 for x in A) - sum(strength(d) - 1 for d in B)


def profiles():
    for delta in (-2, 0, 2):
        za = 4 + 2 * delta
        zb = 4 - 2 * delta
        for u in range(6, 9):
            for v in range(6, 15 - u):
                for A in candidates(u, delta):
                    for B in candidates(v, -delta):
                        if (A, B) > (B, A):
                            continue
                        if sum(x % 2 == 0 for x in A + B) != 6:
                            continue
                        if sum(A) - 3 * u - sum(B) + 3 * v != delta:
                            continue
                        lo = max(zb + sum(A) + v, za + sum(B) + u - delta)
                        hi = min(upper(A, B, za), upper(B, A, zb) - delta)
                        if lo <= hi:
                            yield A, B, delta, lo, hi.numerator // hi.denominator


if __name__ == "__main__":
    print("A degrees, B degrees, a-b, lower b, upper b")
    for row in profiles():
        print(*row)
