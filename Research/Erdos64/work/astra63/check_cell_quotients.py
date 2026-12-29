"""Finite controls for PhysicalCellQuotients and LogicalCellQuotients.

This script checks arithmetic and small independent models. No claim of
formal verification or a complete graph census beyond the stated ranges.
"""
from itertools import combinations, product
from math import gcd
from random import Random


def passes(lo, hi):
    return 1 << (max(4, lo)-1).bit_length() <= hi


def fold_controls():
    checked = 0
    for a in range(2, 129):
        for b in range(2, 129):
            assert passes(a+b+1, 2*a+3 + 2*b+3 + 1)
            for extension, extension2 in product((0, 1), repeat=2):
                lo = a+b+extension+extension2
                hi = 2*a+2*b+6+extension+extension2
                assert passes(lo, hi)
                assert passes(lo+2, hi+2)
                checked += 1
            assert passes(a+1, 2*a+4)
            assert passes(a+2, 2*a+5)
            assert passes(a+3, 2*a+6)
            assert passes(a+4, 2*a+7)
    return checked


def root_deficit():
    cases = 0
    # Each lost contact contributes one ordinary apex incidence (direct)
    # or two (a transferred arm), charged at distinct original base sites.
    for n in range(3, 13):
        for row in product((0, 1, 2), repeat=n):
            live = row.count(0)
            if live > 1:
                continue
            if 2 in row:
                assert sum(row) >= 3
            if not sum(row) >= 3:
                assert n == 3 and live == 1 and row.count(1) == 2
            cases += 1
    return cases


def layouts(rng):
    tested = 0
    for _ in range(3000):
        R = 2*rng.randint(4, 100)
        D = R // 2
        T = rng.randint(4, 200)
        g = 1 / rng.randint(96, 500)
        B = rng.randint(2, 20000)
        K = int(100*(B+T+20)*R/(g*D)) + 1
        T0 = B+T+7
        assert 3*g*D*((K-1)/2 - T0) - 8*R*T0 - (g*D/8)*((K+1)/2+K+1) - 6 >= 10*R
        tested += 1
    return tested


def semigroups():
    tested = 0
    for size in range(2, 7):
        for M in combinations(range(1, 15), size):
            d = gcd(*(y-M[0] for y in M))
            if d not in (1, 2):
                continue
            S = {0}
            for _ in range(20):
                S = {z+y for z in S for y in M}
                if any(z+d in S for z in S):
                    break
            assert any(z+d in S for z in S)
            tested += 1
    return tested


def four_coordinates():
    tested = 0
    for vals in product(range(5), repeat=3):
        spans = [64 * (1 << x) for x in vals]
        # Three dyadic gaps cannot have all contiguous sums dyadic.
        targets = [spans[0]+spans[1], spans[1]+spans[2], sum(spans)]
        assert any(y & (y-1) for y in targets)
        tested += 1
    return tested


if __name__ == "__main__":
    assert __debug__
    print("access combinations", fold_controls())
    print("at most one remaining site", root_deficit())
    print("all-scale chain constants", layouts(Random(294161)))
    print("bounded variation menus", semigroups())
    print("four-coordinate contradictions", four_coordinates())
