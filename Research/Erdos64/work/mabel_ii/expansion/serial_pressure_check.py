"""Exact finite checks for serial_pressure. All sets contain zero after translation."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd
import random

stats = Counter()
rng = random.Random(711441)


def add(A, B):
    return {x+y for x in A for y in B}


def width(A):
    best, run = 0, 0
    for x in range(1, max(A)+1):
        run = run + 1 if x in A and x-1 in A else 0
        best = max(best, run)
    return best


def check(sets, alphas):
    sets = sorted(sets, key=lambda A: -max(A))
    ds = list(map(max, sets))
    fs = [len(A)-1 for A in sets]
    ws = list(map(width, sets))
    pair = [max(0, u+v-d) for u, v, d in zip(fs, fs[1:], ds)]
    sums = {0}
    for A in sets:
        prev = sums
        sums = add(prev, A)
        if max(prev):
            assert len(sums)-1 >= min(max(prev)+len(A)-1,
                                      len(prev)-1+2*(len(A)-1)-1)
        stats["integer additions"] += 1
    w = width(sums)
    assert sum(ws) <= w
    for parity in (0, 1):
        assert 2*sum(pair[parity::2]) <= w
    assert sum(pair) <= w
    n = len(sets)
    for alpha in alphas:
        b = [max(0, alpha*d-f) for d, f in zip(ds, fs)]
        goal = alpha*(2*sum(ds)-ds[0])-(n-1)
        assert len(sums)-1+w >= goal-2*sum(b)
        if all(ws):
            C = max(F(v, z) for v, z in zip(b, ws))
            assert len(sums)-1+(1+2*C)*w >= goal
        stats["pressure inequalities"] += 1
    stats["nontrivial width credits"] += sum(pair) > 0
    if ds[0] != ds[-1]:
        stats["unequal diameters"] += 1


def rates():
    for k in range(1, 11):
        c = F(1, 4*k)
        for j in range(1, 12):
            eps = F(j, 12)
            alpha, m, C = c, 0, 0
            while alpha < 1+eps/4:
                alpha *= 1+eps/2
                m += 1
                C = 1+2*C
            assert C == 2**m-1 and alpha >= 1+C*eps/(4*2**m)
            omega, sigma = eps/(4*2**m), c*eps/1000
            rho = min(c*eps/20, sigma*omega/4)
            assert 2*rho+rho/c <= eps/2
            assert (1-rho)*(1+eps)/2 - 24*sigma/c - 2*rho >= F(1, 2)+eps/4
            assert omega*sigma >= rho and omega*eps/2 >= rho
            if m < 75:
                z = omega
                while z < F(1, 2):
                    assert z*(1+eps)-rho >= z*(1+eps/2)
                    z *= 1+eps/2
                assert F(1, 2)*(1+eps)-rho >= F(1, 2)+eps/4
            stats["rational parameters"] += 1
            for count in (2, 4, 9):
                v = (1+eps)/(2*count-1)
                assert (2*count-1)*v == 1+eps
                stats["activation thresholds"] += 1


if __name__ == "__main__":
    data = []
    for i in range(1, 32):
        A = {0} | {k+1 for k in range(5) if (i >> k) & 1}
        if gcd(*A) == 1:
            data.append(A)
    for sets in combinations_with_replacement(data, 3):
        check(sets, [F(1, 4), F(1, 2), F(3, 5), F(1)])
    for _ in range(1500):
        sets = []
        for _ in range(rng.randrange(2, 14)):
            n = rng.randrange(2, 23)
            sets.append({0, 1, n} | set(rng.sample(range(n), rng.randrange(n))))
        check(sets, [F(rng.randrange(1, 40), 36)])
    rates()
    for key, n in sorted(stats.items()):
        print(key, n)
    print("OK")
