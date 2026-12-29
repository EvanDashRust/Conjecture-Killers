"""Finite local-interval and integer-set tests for local_minimum_prices.md."""
from itertools import combinations, product
from random import Random


def check_overlaps():
    count = 0
    for t in (8, 16, 64, 1024, 2**40):
        L = min(45, t//4)
        costs = sorted({1, 2, t, max(1, t-1), max(1, L-1), L, L+1})
        for a, b, d in product(costs, costs, range(1, L)):
            ra, rb = 2*t-a, 2*t-b
            if min(a, b) > d:
                tests = [(t, 0)]
            else:
                tests = []
            for P, h in tests + [(2*t, max(a,b))]:
                lo, hi = 2*P-rb-d, ra
                assert lo == max(1, lo)
                assert hi == min(hi, 2*P-1-d)
                for w in range(h, d-h+1):
                    assert lo <= P-w <= hi
                count += 1
    print("Suffix-overlap regimes, including t = 2^40", count)


def check_reflections():
    count = 0
    for t in (16, 32, 64, 128):
        for x, y, z in combinations(range(0,t//4), 3):
            for P, h in ((t, 0), (2*t, 1), (2*t, 4)):
                for d in range(max(1,h), min(y-x,z-y)-h+1):
                    a, b = y-d, y+d
                    assert x+h <= a <= y-h
                    assert y+h <= b <= z-h
                    assert x+h <= b <= z-h
                    assert 2*P-(P-a)-y == P-b+y
                    count += 1
    print("Three-overlap mirror identities", count)


def check_windows():
    count = 0
    for b in range(2,90):
        for h in range(b//2+1):
            groups = {}
            for r in range(1,b):
                m = min(r,b-r)
                if m <= 2*h:
                    continue
                z = 1 << (m.bit_length()-1)
                groups.setdefault((r < b-r,z,4*(m-z)//z), []).append(r)
            for g in groups.values():
                for r,s,u in combinations(g,3):
                    vals=(r+s-u,s+u-r,u+r-s)
                    assert len(set(vals)) == 3
                    assert h <= min(vals) <= max(vals) <= b-h
                    assert {sum(p)//2 for p in combinations(vals,2)} == {r,s,u}
                    count += 1
    print("Triples in dyadic distance bands", count)


def check_shifts():
    count = 0
    rng = Random(2212026)
    for J in (10, 20, 101, 10000):
        for U in (100*J+1,101*J,500*J,10**15):
            for k in (1, 2, U//(20*J), (U+20*J-1)//(20*J),
                      1+U//(20*J), U, rng.randrange(1,U)):
                if (k-1)*20*J < U:
                    assert 20*(U-2*k-(k+1)*J) >= U
                count += 1
    print("Sibling or bare-window inequalities", count)


def check_additions():
    count = 0
    for n in range(3,13):
        for mask in range(1<<(n-2)):
            X = [0] + [j+1 for j in range(n-2) if mask >> j & 1] + [n-1]
            holes = n-len(X)
            K = max(b-a for a,b in zip(X,X[1:]))
            for r in range(1, n+3):
                gain = len({x+y for x in X for y in range(r+1)}) - len(X)
                assert K*gain >= holes*min(K,r)
                count += 1
    print("Interval additions to menus with holes", count)


if __name__ == "__main__":
    check_overlaps()
    check_reflections()
    check_windows()
    check_shifts()
    check_additions()
