"""Finite arithmetic and path tests supplementing Density.md."""
from fractions import Fraction as F
from itertools import product, combinations

prob = [F(1, 6), F(3, 16), F(17, 80)]
assert 1 - 3 * max(prob) >= F(1, 6)
gains = [q * (2 - b * max(prob)) for b, q in enumerate(prob)]
assert min(gains) == F(1, 3)
print("ordinary gains", *(str(g) for g in gains))


def check_counts():
    # Use X at its upper bound since the excess increases with X.
    rows = 0
    for delta, r, c, k, b, d, p in product(range(3), range(5), range(13),
                                           range(5), range(5), range(3), range(5)):
        if r > 1 + 2 * delta or abs(b - 2) > delta or d > b or p > b:
            continue
        if d == c == 0 or (not delta and p) or (r >= 2 and p > 2):
            continue
        if r == 4 and b > 2 and p:
            continue
        if delta == 1 and r == 3 and (b != 2 or (d and p)):
            continue
        if delta == 1 and r == 2 and b == 3 and p > 1:
            continue
        rows += 1
        a = 2 + 2*c + 2*k + 4*delta - 2*r
        x = 3*(c - int(d == 0)) + 4 - r + k
        gain = 0
        if (delta, r) == (1, 3) and c == 0:
            x = 0
        if (delta, r, b) == (1, 2, 3):
            gain = 4
        if (delta, r, k) == (0, 1, 0):
            x = min(x, 8*c+d)
            if c == 0:
                # X=2 uses j or rank. One designation suffices otherwise.
                gain = 2 if x == 2 else 1
            elif d:
                gain = {1: 2, 2: 1}.get(c, 0)
        assert x+p+2*min(p, max(b-2, 0))-gain <= 2*a, (delta,r,c,k,b,d,p)
    print("arithmetic rows", rows)


def check_paths():
    rows = 0
    for s in range(1, 41):
        for i, j in combinations(range(1, 3*s+1), 2):
            t, count = 1, 0
            while t <= 3*s-2:
                if t in (i, j) or t+2 in (i, j):
                    t += 1
                else:
                    t += 3
                    count += 1
            assert (count < s-1) == (i % 3 == 0 and j == i+1)
            rows += 1
    print("two-hole tests", rows)


check_counts()
check_paths()
