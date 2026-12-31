"""Finite arithmetic controls for signed_reserve_growth and small_signed_intervals."""
from collections import Counter
from itertools import combinations
from math import gcd, sqrt
from random import Random

rng = Random(641037)
stats = Counter()


def powerset(n):
    for t in range(1, n + 1):
        yield from map(set, combinations(range(n), t))


def sumset(X, Y, q=0):
    return {((x + y) % q if q else x + y) for x in X for y in Y}


def check_modulus(q):
    subsets = [x for x in powerset(q) if 0 in x]
    for A in subsets:
        if gcd(*A, q) != 1:
            continue
        D = sumset(A, {-x for x in A}, q)
        sizes = [len(D), len(sumset(D, D, q))]
        for X in subsets:
            if 2 * len(X) > q:
                continue
            b = len(sumset(X, A, q)) - len(X)
            for h, d in enumerate(sizes, 1):
                assert 20 * h * b >= min(len(X), d)
                stats["cyclic additions"] += 1


def check_reserves(H):
    def menu():
        a = {0, rng.randint(1, H), rng.randint(1, H)}
        if gcd(*a) > 1:
            a.add(rng.randint(1, H))
        return a

    def reserve():
        S = {0}
        while any(2 * len({x % q for x in S}) <= q for q in range(2, H + 1)):
            S = sumset(S, menu())
        return S

    def side():
        S = sumset(reserve(), reserve())
        assert all(len({x % q for x in S}) == q for q in range(1, H + 1))
        for _ in range(18):
            m = menu()
            Y = sumset(S, m)
            assert len(Y) >= len(S) + max(m)
            S = Y
        return S


    L, R = side(), side()
    w = max(L) + max(R)
    h = w + 2 - len(L) - len(R)
    if h <= min(max(L), max(R)):
        S = sumset(L, R)
        assert all(u in S for u in range(h, w - h + 1))
        stats["central boxes"] += 1


def check_bad_model(H):
    t = int((sqrt(2) - 1) * H)
    assert gcd(t, H) == 1
    n = H // 10
    b = pow(t, -1, H)
    # b is chosen solely to prescribe the rotation of residue classes of sums.
    hits = {u * b % H for u in range(n + 1)}
    assert {x * t % H for x in hits} == set(range(n + 1))
    longest = 0
    for d in range(1, 13):
        run = 0
        for i in range(2 * H):
            run = run + 1 if i * d % H in hits else 0
            longest = max(run, longest)
    print(f"H={H}, n={n}, maximum consecutive grid length for steps 1..12: {longest}")


for q in range(2, 10):
    check_modulus(q)
for _ in range(250):
    check_reserves(rng.randrange(4, 32))
for prime in (1009, 10007, 100003):
    check_bad_model(prime)
for key in sorted(stats):
    print(key, stats[key])
