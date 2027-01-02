"""Discrete controls for the stronger growing-tail tests."""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(640202)
counts = Counter()


def guard_test(w, n):
    B = 1+w
    D = 32*B
    intervals = []
    for _ in range(300):
        i = rng.randrange(n-1)
        j = rng.randint(i+1, n)
        intervals.append((i, j))
    remaining = intervals[:]
    guards = []
    while remaining:
        b = min(j for i, j in remaining)
        guards.append(b)
        remaining = [(i, j) for i, j in remaining if i > b+w]
    for i, j in intervals:
        b = next(g for g in guards if i <= g+w and j >= g)
        if j-i >= D:
            assert any(i + D//8 <= c <= j-D//8 for c in (b-D//4, b+D//4))
            counts["trimmed guard hits"] += 1
        else:
            assert i >= b-D and j <= b+w+D
            counts["short interval payments"] += 1


def displaced(w):
    # x lies off the original rail, on a chosen exact detour from i to j.
    i = 0
    for j in range(2, 26):
        for x in range(1, j):
            for u in range(-30, j+31):
                if u in (i, j):
                    continue
                upper = min(abs(i-u)-(x-i), abs(j-u)-(j-x))
                lower = max(1, abs(i-u)-(x-i)-w, abs(j-u)-(j-x)-w)
                if lower > upper:
                    continue
                assert u < i or u > j
                near, far = (i, j) if u < i else (j, i)
                for length in {lower, upper}:
                    assert abs(u-x)-w <= length <= abs(u-x)
                    sig_near = abs(u-near)-abs(x-near)-length
                    sig_far = abs(u-far)-abs(x-far)-length
                    assert 0 <= sig_near < sig_far <= w
                    assert sig_far-sig_near == 2*abs(x-near)
                    counts["temporary off-rail prices"] += 1


def nested(w):
    B = 1+w
    for _ in range(200):
        gap = rng.randint(3*B, 10*B)
        n = rng.randint(1, 30)
        tips = sorted(rng.sample(range(-gap-100, -gap), n))
        partners = sorted(rng.sample(range(gap, gap+100), n), reverse=True)
        prices = [b-a-rng.randint(0,w) for a,b in zip(tips, partners)]
        assert 2*sum(prices) >= n*n
        counts["owner cost inequalities"] += 1
        # At one power and direction, two substantially separated
        # station coordinates cannot have nested contact intervals.
        P = 2**rng.randint(11, 16)
        K = 13
        C = 4*K*K
        r1 = rng.randint(-100, 100)
        r2 = r1 + 5*C*B
        for sign in (-1, 1):
            t1 = r1 + rng.randint(-K-w, K+w)
            t2 = r2 + rng.randint(-K-w, K+w)
            b1 = r1 + sign*P + rng.randint(-C*B, C*B)
            b2 = r2 + sign*P + rng.randint(-C*B, C*B)
            assert t1 < t2 and b1 < b2
            counts["ordered station pairs"] += 1


for w in range(0, 16):
    guard_test(w, 1200)
    displaced(w)
    nested(w)
for key in sorted(counts):
    print(key, counts[key])
