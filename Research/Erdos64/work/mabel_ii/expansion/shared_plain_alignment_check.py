"""Run python -B shared_plain_alignment_check.py with no dependencies."""
from itertools import combinations, product
from fractions import Fraction as Q


def donor_geometry():
    tests = 0
    for a, x, p in combinations(range(20), 3):
        for d, u, v in product((1, 2), (3, 5, 9, 100), (2, 6, 90)):
            # v includes the donor part and the earlier spoke.
            left = v + d - (x-a)
            right = d + u - (p-x)
            outer = v + u - (p-a)
            assert left + right - outer == 2*d
            tests += 1
    return tests


def pairs():
    total = exact = nonaligned = 0
    for i, j, k in combinations(range(12), 3):
        for a, b, c in product(range(1, 8), repeat=3):
            u, v, w = a+b-(j-i), b+c-(k-j), a+c-(k-i)
            assert u+v-w == 2*b and (u or v or w)
            if a <= 2:
                assert v-w-u == 2*(j-i-a)
                if a != j-i:
                    assert v-w-u
                    nonaligned += 1
            if not u and not w:
                assert v and j-i <= 14 and k-i <= 14
                exact += 1
            total += 1
    return total, exact, nonaligned


def scales():
    cases = 0
    for i, j, k in product(range(2, 14), repeat=3):
        a = Q(1, i)
        sigma = a/(10*j)
        theta = sigma/11
        delta = Q(1, k**10)
        gamma = min(theta, delta)/21
        assert 2*gamma < theta/2
        assert 2*gamma < delta
        assert sigma-2*gamma > sigma/4
        assert a-2*gamma > a/2
        cases += 1
    return cases


if __name__ == "__main__":
    print("Reconnected donor tripods", donor_geometry())
    print("Panel prices, two exact starts, unaligned identities", pairs())
    print("Separated span thresholds", scales())
