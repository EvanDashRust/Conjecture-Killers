"""Finite order, crossing-charge and saturation checks."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from random import Random


def power(a):
    return a >= 4 and not a & (a-1)


def test_orders():
    n = 0
    for u, v in permutations(range(60), 2):
        for p in (4, 8, 16, 32, 64, 128):
            for a in (p+v-u, p+u-v):
                if a <= 0:
                    continue
                if (u+a == v+p and v < u) or (u-a == v-p and v > u):
                    length = abs(u-v)+p+a
                    assert length == 2*p and power(length)
                    n += 1
    print('wrong-order physical closures', n)


def test_account():
    rng = Random(6409)
    charges = 0
    exact = 0
    for run in range(600):
        n = rng.randrange(15, 75)
        x = [2*i for i in range(n)]
        prices = [1 << rng.randrange(2, 8) for _ in x]
        radii = [rng.randint(4, 95) for _ in x]
        dmax = {}
        for k in range(2, 7):
            d = 1 << k
            counts = Counter(u // d for u, b in zip(x, radii) if d <= b < 2*d)
            dmax[d] = max(counts.values(), default=0)
        for v, p in zip(x, prices):
            pay = sum((Fraction(1, b) for u, b in zip(x, radii)
                       if abs(u-v) <= b and p <= b <= 5*p), Fraction(0))
            bound = sum((5*Fraction(h, d) for d,h in dmax.items()
                         if d <= 5*p and 2*d > p), Fraction(0))
            assert pay <= bound
            charges += 1
        for i in range(1, n-1):
            b = min(radii[i], 2*i, 2*(n-1-i))
            u = x[i]
            plus = {v+p-u for v,p in zip(x, prices) if u < v < u+b and v+p <= u+b}
            minus = {u-v+p for v,p in zip(x, prices) if u-b < v < u and v-p >= u-b}
            matched = plus & minus
            miss = b//2-len(matched)
            assert miss >= 0
            too_high = sum(abs(v-u) <= b and p > b for v,p in zip(x, prices))
            assert too_high <= 2*miss+1
            for v,p in zip(x, prices):
                if u < v < u+b and v+p-u in matched:
                    assert u-b <= v-p < u+b
                if u-b < v < u and u-v+p in matched:
                    assert u-b < v+p <= u+b
            exact += 1
    print('individual charges', charges, 'saturated interval estimates', exact)


if __name__ == '__main__':
    test_orders()
    test_account()
