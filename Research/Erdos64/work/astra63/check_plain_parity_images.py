"""Finite arithmetic controls for half_linear_prices and plain_parity_images."""
from itertools import product
from collections import Counter
from random import Random
from math import isqrt


def dyadic(x):
    return x >= 4 and x & (x-1) == 0


def activated(d, prices, change):
    return any(dyadic(d+t-r) for t in prices
               for r in ([0, 2] if change else [0]))


def primary(x, p, S):
    return (x-1, x+1) if p == 1 else (x+p, x-p+S)


def images():
    S, powers = 256, [4, 8, 16, 32, 64]
    choices = [(1, 1)] + list(product(powers, [3, 5, 9, 17, 33, 65]))
    c = Counter()
    for (p,a),(q,b) in product(choices, repeat=2):
        for d in range(2, S+70):
            change = d % 2 == 1 or d >= 96
            if activated(d, [p+q, p+b, a+q, a+b], change):
                continue
            X, Y = set(primary(0,p,S)), set(primary(d,q,S))
            assert len(X | Y) == 4
            assert S-a not in X | Y and S+d-b not in X | Y
            if change:
                assert S-a != S+d-b
            c["pairs"] += 1
            c["across"] += int(change)
            c["same optional image"] += int(S-a == S+d-b)
    print("reference", dict(c))


def reverse():
    S = 512
    powers = (4, 8, 16, 32, 64)
    # Every possible small cap pair. Check offsets against points away
    # from the two actual columns, including on both sides of S.
    records = [(a,b,a+b-2) for a,b in product(range(3,66),repeat=2)
               if dyadic(a+b-2)]
    forced, probes, double = 0,0,0
    for a,b,D in records:
        t,s = a,2-b+S
        for p,q in product(powers, repeat=2):
            visible = set(primary(0,p,S)) | set(primary(2,q,S))
            if t in visible and s in visible:
                assert (a,b) in ((p,p+2),(q+2,q))
                forced += 1
        for r in powers:
            for y in (t-r,t+r-S,s-r,s+r-S):
                if y <= -2 or y >= 4:
                    assert dyadic(abs(y)+r+a) or dyadic(abs(y-2)+r+b)
                    probes += 1
        for aa,bb,DD in records:
            if a-aa >= 4:  # t collision
                assert b+aa+(a-aa)-2 == D
                double += 1
            if bb-b >= 4:  # s collision
                assert b+aa+(bb-b)-2 == DD
                double += 1
    print("reverse solutions, endpoint, outside, disjoint",
          len(records),forced,probes,double)


def small_odd():
    S = 256
    c = 0
    for a,p in product(range(3,66,2), (4,8,16,32,64)):
        # Any odd cost transferred wholly inside the block.
        for marker in (a, S-a):
            for y in (marker-p,marker+p-S):
                if -a <= y <= a and (y % 2):
                    continue
                assert dyadic(abs(y)+p+a)
                c += 1
    print("small odd collisions", c)


def budgets():
    rng = Random(6412)
    for _ in range(25000):
        m = rng.randrange(4,10**18)
        k = rng.randrange(3,m)
        A = rng.randrange(m+1)
        f = rng.randrange(A+1)
        U = m-A
        E = rng.randrange(k+1)
        G = rng.randrange(1,1001)
        if (U-f)*G >= A-E*G:
            assert (2*G+1)*(U-f) >= m - 2*G*E
        H = rng.randrange(1,m)
        T = isqrt(H*m)
        assert H*(1+m//(T+1)) <= H+T
        assert H*(m//(T+1)) <= T
    print("frontier and segment budgets", 25000)
    for da,db,x,y in product(range(-4,5), [0], range(5), range(5)):
        if x+y <= 4 and 2*da-x <= 2*db-2 and 2*db-y <= 2*da-2:
            assert x+y == 4 and x%2 == y%2 == 0
            assert (x,y) == (2+2*da, 2-2*da)
    print("all three four-port splits checked")


if __name__ == "__main__":
    images()
    reverse()
    small_odd()
    budgets()
