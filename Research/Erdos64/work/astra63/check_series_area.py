"""Small price-set controls for series_density.md and series_area.md.

The examples are formal price sets. They do not assert that an irreducible
dyadic-free full pole realizes any particular set. Python 3.10+.
"""
from itertools import combinations, combinations_with_replacement
from math import gcd


def power(x):
    return x > 0 and x & (x - 1) == 0


def f(A):
    return len(A) - 1


def m(A):
    return max(A)


def d(A):
    return max(A) - min(A)


def s(A):
    return 2 * f(A) - m(A)


def shift(A, k):
    return frozenset(a + k for a in A)


def plus(A, B, z=0):
    return frozenset(a + b - z for a in A for b in B)


def primitives():
    for k in range(2, 7):
        for A in combinations(range(2, 11), k):
            if m(A) < 2 * min(A) + 1:
                continue
            gaps = [a - min(A) for a in A]
            if gcd(*gaps) == 1 and min(b - a for a, b in zip(A, A[1:])) <= 2:
                yield frozenset(A)


def matches(n):
    partner = {}
    while n:
        D = 1 << n.bit_length()
        for i in range(D - n, n + 1):
            partner[i] = D - i
        n = D - n - 1
    return partner


def algebra():
    Ps = list(primitives())
    sums = small = forks = strict = 0
    for k in range(1, 513):
        pair = matches(k)
        assert set(pair) == set(range(1, k + 1))
        assert all(pair[pair[i]] == i and power(i + pair[i]) for i in pair)
    for X, Y in combinations_with_replacement(Ps, 2):
        if d(X) < d(Y):
            X, Y = Y, X
        for z in (0, 1):
            S = plus(X, Y, z)
            assert f(S) >= min(d(X) + f(Y), f(X) + 2*f(Y) - (d(X) == d(Y)))
            assert s(S) >= s(X) + s(Y) + z
            assert m(S) >= 2 * min(S) + 1
            sums += 1
            if len(X) >= d(Y)**2:
                assert f(S) >= f(X) + d(Y)
                small += 1
    for Y in Ps:
        for step in (1, 2, 7, 10):
            X = frozenset(range(0, d(Y)**2 * step, step))
            assert f(plus(X, Y)) >= f(X) + d(Y)
            small += 1
    options = [frozenset((1,))] + [shift(X, 1) for X in Ps
                                    if any(power(x + 1) for x in X)]
    for A, D in combinations_with_replacement(options, 2):
        if any(power(x + y) for x in A for y in D):
            continue
        if m(A) > m(D):
            A, D = D, A
        S = shift(D, -1)
        P = shift(A | D, 1)
        if m(P) < 2 * min(P) + 1:
            continue
        partner = matches(m(A))
        winners = {i for i in A if partner[i] in A}
        assert len(winners) >= 2 * len(A) - m(A)
        assert not (winners & D)
        gain = max(0, s(shift(A, -1))) if m(A) > 1 else 0
        assert s(P) >= s(S) + 2*gain
        assert s(P) == s(S) + 2*(len(A - D) - 1)
        forks += 1
        strict += int(s(P) > s(S))
    print("primitive sets", len(Ps), "binary series", sums,
          "full diameter tests", small, "fork tests", forks,
          "strict", strict, "involutions", 512)


def paths():
    # Check shifted prefix counts by expanding from all earlier labels.
    count = [0] * 9
    stats = [0] * 4

    def extend(K0, K, labels, rungs, C):
        n = len(labels)
        count[n] += 1
        if n == len(count) - 1:
            return
        j = n + 1
        b = max(K0)
        cont = shift(K, 2)
        for p in (1, 4, 8, 16):
            if p > b + 2*j or any(power(p + a) for a in cont):
                continue
            out = cont | {p}
            assert len(out) == len(K) + 1
            pp = labels + [p]
            largest = {p} if p == 1 else {p} | {
                a for a in cont if not any(power(a + x) for x in cont)}
            # Each subset containing p is allowed locally. Test the largest.
            A = frozenset(largest)
            assert not any(power(x + a) for x in cont for a in A)
            r = m(A)
            err = max(C, (r + 1)//2 - len(A))
            H = b + err + 1
            def crossings(x):
                return sum(2*k - a < x <= 2*k for k, a in enumerate(pp, 1))
            for t in range(0, b + 2*j + 1):
                F = crossings(2*j - t)
                assert sum(a <= t for a in out) <= b + t//2 + 1 - F
                stats[0] += 1
            assert crossings(2*j - r) <= H
            for i, B in enumerate(rungs, 1):
                delta = j - i
                assert not any(power(x + y + 2*delta) for x in A for y in B)
                stats[1] += 1
                for D in (4, 8, 16, 32):
                    t = m(B) + r + 2*delta - D + 1
                    if not 1 <= t <= min(m(B), r):
                        continue
                    u = sum(a > r - t for a in A)
                    v = sum(a > m(B) - t for a in B)
                    assert u + v <= t
                    x = 4*j - 2*i + m(B) - D + 1
                    assert x == 2*j - r + t and crossings(x) <= 2*H
                    stats[2] += 1
            if len(A) > 1:
                stats[3] += 1
            extend(K0, out, pp, rungs + [A], err)

    for k in (1, 2, 3):
        for data in combinations(range(1, 10), k):
            K = frozenset(data)
            extend(K, K, [], [], 1)
    print("one-new-price chains by depth", count)
    print("prefix tests", stats[0], "rung pairs", stats[1],
          "reflected cut tests", stats[2], "multiple prices", stats[3])


def seed():
    # Small explicit instance of the bounded-menu seed calculation.
    # B=5. Only the difference and spread assumptions are used here.
    rows = ((2, 4, 5), (2, 3, 5), (3, 4, 5))
    checks = 0
    for choices in combinations_with_replacement(rows, 28):
        reach = frozenset({0})
        for row in choices:
            reach = plus(reach, row)
        a, b = min(reach) + 30, max(reach) - 30
        if b - a < 12:
            continue
        assert set(range(a, b + 1)) <= reach
        for z in (0, 1):
            for X in ((2, 9), (3, 12), (5, 11)):
                full = plus(reach, X, z)
                assert set(range(a + min(X) - z, b + max(X) - z + 1)) <= full
                checks += 1
    print("seed plus extreme-pair tests", checks)


if __name__ == "__main__":
    algebra()
    paths()
    seed()
