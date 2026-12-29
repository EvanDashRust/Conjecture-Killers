"""Finite arithmetic checks for the two-scale physical chain proof."""
from fractions import Fraction
from itertools import product
from math import ceil


def top_power(x):
    return 1 << (max(1, ceil(x))-1).bit_length()


def regular_children():
    tests = 0
    ratios = {Fraction(i, j) for j in range(1, 32) for i in range(1, j+1)}
    for rho, t, cost in product(sorted(ratios), (1, 2, 3, 15, 101, 1024),
                                (1, Fraction(7, 2), 25, 1000)):
        small = top_power(1024*t/rho)
        for scale in (1, 2, 1024):
            D = scale*top_power(65536*t*(cost+1)/rho)
            W = ceil(cost)
            S = D//small
            assert S*small == D
            gap = (D-W)//S-1
            assert gap >= 2 and 14*D+gap*S <= 16*D
            assert (gap-1)*S >= Fraction(D, 4)
            shortest = (gap-1)*S+1
            longest = (gap+1)*S-1
            assert shortest > D-W-3*S
            assert longest+W <= D
            rank_gap = Fraction(15, 1024)*rho*D
            assert D-shortest+W <= Fraction(4, 1024)*rho*D/t <= rank_gap/t-1
            tests += 1
    return tests


def pooled_runs():
    tests = 0
    for cap in range(1, 6):
        for totals in product(range(cap+1), repeat=5):
            # Totals may be zero after omissions, and surviving records can
            # occur at any positions inside the runs.
            positions = [j for j, n in enumerate(totals) for _ in range(n)]
            for i, x in enumerate(positions):
                for j in range(i+1, len(positions)):
                    assert (positions[j]-x+1)*cap >= j-i
                    tests += 1
    return tests


def costs():
    for e in range(2, 5000):
        assert 1000*(e-1)-102*e >= 398*e
    for k in (1 << i for i in range(80)):
        for e in (100*k+1, 101*k, 1000*k, 10**6*k):
            # A long run needs a positive linear loss against the stated
            # 3/2 image capacity.
            assert 3*(1000*(e-1)-102*e) >= 2000*(e+4*k+1)+400*e


if __name__ == '__main__':
    assert __debug__
    print("Regular-parent inequalities", regular_children())
    print("Pooled retained pairs", pooled_runs())
    costs()
    print("Short and long run losses passed.")
