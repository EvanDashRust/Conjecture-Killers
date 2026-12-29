"""Finite stress checks for AllScaleResidues.md and AllPackingScales.md."""
from itertools import product
from math import gcd
from random import Random


def order_two(u):
    if u == 1:
        return 1
    x = 1
    for i in range(1, u + 1):
        x = 2*x % u
        if x == 1:
            return i
    raise AssertionError


def tails():
    tested = 0
    for u in range(1, 64, 2):
        for j in range(9):
            p = 2**j
            for rho in range(u):
                shifts = [i for i in range(u) if (rho+i*p-p) % u == 0]
                assert len(shifts) == 1
                for nu in (2, 3, 5):
                    W = (1 << nu) * u
                    k = (1 << nu) + W
                    assert gcd(p, u) == 1
                    residue = (rho + shifts[0]*p) % W
                    start = k * (W + residue)
                    assert (start - (1 << nu)*p) % W == 0
                    target = (1 << nu) * p
                    while target < start:
                        target <<= order_two(u)
                    if start >= (1 << nu)*p:
                        assert start <= target <= (1 << order_two(u))*start
                        assert (target-start) % W == 0
                    tested += 1
    return tested


def path_prices(rng):
    wide = narrow = 0
    for _ in range(5000):
        W = rng.choice((12, 20, 24, 28, 60, 84, 120))
        u = W
        while u % 2 == 0:
            u //= 2
        lam = 1 << order_two(u)
        D = 256 * W * lam
        s = D // (64 * lam)
        # Endpoint coordinates have matching residues in the fixed-power case.
        width = rng.randrange(5*W)
        candidates = [x for x in range(W, s+width+1, W)]
        a = rng.choice(candidates)
        assert 2*a-(a+width) <= s
        if width >= W - 1:
            low = rng.randrange(1, 300)
            end = low + W * rng.randint(1, 20)
            arithmetic = range(low, end+1, W)
            obtained = {x+y for x in arithmetic for y in range(a, a+width+1)}
            assert obtained == set(range(low+a, end+a+width+1))
            wide += 1
        else:
            assert a <= s+W
            assert (lam-1)*a <= D // 32
            narrow += 1
    return wide, narrow


def scale_projection():
    tested = 0
    for size in (2, 3):
        for data in product(range(12), repeat=size):
            scales = sorted(data)
            if size == 2 or scales[0] == scales[1]:
                groups = [(scales[0], scales)]
            else:
                groups = [(scales[0], scales[:2]), (scales[1], scales[1:])]
            assert sum(len(g)-1 for _, g in groups) == size-1
            assert len({D for D, _ in groups}) == len(groups)
            for D, group in groups:
                assert min(group) == D
                assert sum(x > D for x in group) <= 1
            tested += 1
    return tested


def geometric():
    tests = 0
    for exponent in range(10, 100, 10):
        for factor in (1, 2, 3, 5, 8):
            r = (1 << exponent)*factor
            for lam in (2, 4, 16):
                for exp in range(12, exponent):
                    D = 1 << exp
                    step = D // (64*lam)
                    pieces = (r+step-1)//step
                    assert pieces <= 256*lam*r//D
                    tests += 1
    return tests


if __name__ == "__main__":
    assert __debug__
    print("odd tail and common residue cases", tails())
    print("wide and narrow path intervals", path_prices(Random(29413)))
    print("pair/triple scale assignments", scale_projection())
    print("path count checks", geometric())
