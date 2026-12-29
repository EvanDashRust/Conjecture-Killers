"""Small-instance controls for scale_movement.md and subquadratic_prices.md."""
from itertools import combinations, combinations_with_replacement
from math import gcd, ceil
from fractions import Fraction


def summed(menus):
    X = {0}
    for A in menus:
        X = {i+j for i in X for j in A}
    return X


def longest(X):
    best = 0
    for x in X:
        if x-1 not in X:
            y = x
            while y+1 in X:
                y += 1
            best = max(best, y-x)
    return best


def packets():
    tests = lifts = 0
    for d in range(3, 7):
        n = max(4, d-1)
        sets = []
        for k in range(n, d+2):
            for A in combinations(range(d+1), k):
                if A[0] == 0 and gcd(*A) == 1:
                    sets.append(A)
        # Keep a short deterministic sample for larger d.
        sets = sets[::max(1, len(sets)//8)]
        size = 2*ceil((d-1)/(n-2))+1
        for rows in combinations_with_replacement(sets, size):
            X = summed(rows)
            tests += 1
            assert longest(X) >= d
            for factor in (1, 2):
                cols = [[factor*x+j+1 for x in a] for j, a in enumerate(rows)]
                cols += [[1, 1+factor*d]]*7
                X = summed(cols)
                M = sum(max(a) for a in cols)
                m = sum(min(a) for a in cols)
                E = factor*d*size
                for i in range(m+E, M-E+1):
                    if (M-i) % 2 == 0:
                        assert i in X
                        lifts += 1
    return tests, lifts


def constants():
    a, b = Fraction(1, 40), Fraction(1, 100)
    assert 2-a < 2-Fraction(1, 50)
    assert 2-Fraction(1, 50)-(1-b) == 1-b
    assert 2*b < 1-b
    # Abstract scale ratios from the unabsorbed error argument.
    for L in range(4, 100):
        W = L**3000
        F = L**2
        S, T, H, R = (F*W**i for i in range(3, 7))
        assert (F+T+2*H)**2*W <= R**2
        assert 4*T*L**1000 < H
        assert S*L**4 < T
        assert 2*S*(L**2+R//T)*L**2 < R
        # F' = ceil(4 b L^-980) at each sufficiently large rounded floor b.
        for B in (W//2, S, T, H):
            err = (4*B+L**980-1)//L**980
            assert 1 <= err <= B
            assert (L**2+(B*L+err-1)//err+err*L**4)*L**970 <= B
    return 96


if __name__ == "__main__":
    print("normalized lists and same-parity prices checked", *packets())
    print("scale budget samples", constants())
