"""Enumerate Hall deficiencies, all convex optima, joint covers and scale rows."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from random import Random


def subsets(a):
    a0 = a
    while True:
        yield a
        if not a:
            break
        a = (a-1) & a0


def bits(x):
    while x:
        yield x & -x
        x &= x-1


def smallsystems():
    cases = assignments = failures = 0
    for s in (2, 3, 4):
        full = 2**s-1
        for m in range(1, 6 if s <= 3 else 4):
            for choices in product(range(1, full+1), repeat=m):
                cases += 1
                a = list(bits(full))
                rows = list(product(*(list(bits(b)) for b in choices)))
                loads = [tuple(row.count(x) for x in a) for row in rows]
                assignments += len(rows)
                rates = [0]
                for ell in range(1, m+1):
                    cover = min(ell*t.bit_count()+sum(bool(b & ~t) for b in choices)
                                for t in subsets(full))
                    assert cover == max(sum(min(x, ell) for x in row) for row in loads)
                    rates.append(cover)
                    failures += cover < m
                energy = min(sum(x*x for x in row) for row in loads)
                assert energy == m+2*sum(m-x for x in rates[1:])
                for row in loads:
                    if sum(x*x for x in row) == energy:
                        assert all(sum(min(x, i) for x in row) == rate
                                   for i, rate in enumerate(rates))
    print("Hall systems, assignments, full failures", cases, assignments, failures)


def joint():
    rng = Random(640107)
    tests = 0
    for trial in range(1200):
        s, m, n = (rng.randint(1,4) for _ in range(3))
        full = 2**s-1
        choices = [[rng.randrange(full+1) for _ in range(n)] for _ in range(m)]
        k = rng.randint(1, 3)
        def match(t, i, avail):
            if i == m:
                return 0
            a = match(t, i+1, avail)
            for j in bits(avail):
                if choices[i][j.bit_length()-1] & ~t:
                    a = max(a, 1+match(t,i+1,avail^j))
            return a
        def feasible(i,avail,loads):
            if i == m:
                return 0
            p = feasible(i+1,avail,loads)
            for j in bits(avail):
                for x in bits(choices[i][j.bit_length()-1]):
                    if loads.count(x) < k:
                        p = max(p, 1+feasible(i+1,avail^j,loads+(x,)))
            return p
        z = min(k*t.bit_count()+match(t,0,2**n-1) for t in subsets(full))
        p = feasible(0,2**n-1,())
        triples = [(i,j,x) for i in range(m) for j in range(n)
                   for x in bits(choices[i][j])]
        rng.shuffle(triples)
        a, b, h = set(), set(), Counter()
        for i, j, x in triples:
            if i in a or j in b or h[x] == k:
                continue
            a.add(i)
            b.add(j)
            h[x] += 1
        t = sum(x for x in h if h[x] == k)
        assert all((i in a or j in b or x & t) for i,j,x in triples)
        assert len(a) <= p <= z <= 3*len(a)
        tests += 1
    print("Joint optimum and maximal-cover checks", tests)


def powerrows():
    for i in range(1, 1001):
        d = F(i,4000)
        q = 1+1/(1-d)
        rho = d*q/(q+1-d)
        s = 1+rho*(1+1/q)
        c = rho/q
        r = F(1,2)-d/16
        xi = 1-r
        assert 1/q < (F(1,2)+c)/s < r < F(1,2) < 1-d
        assert s*r-c > xi
        assert (1+c)/s == (3-2*d)/(3-d*d) > 1-d
        assert s*d < 1
        loss = 1-r-d*(1-xi)/2
        assert loss == F(1,2)-3*d/16+d*d/32 < F(1,2)
    print("Exact exponent rows", 1000)


if __name__ == "__main__":
    smallsystems()
    joint()
    powerrows()
