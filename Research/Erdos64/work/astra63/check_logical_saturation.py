"""Finite arithmetic and expansion controls for logical_saturation.md.

Run with Python 3, assertions enabled. No graph-existence or limit assertions.
"""
from fractions import Fraction as F
from random import Random


def pairs(es, a, b):
    if a == b:
        yield 0
        return
    rest = [(x, y) for x, y in es if a != x and a != y]
    for x, y in es:
        if x == a or y == a:
            for t in pairs(rest, x if y == a else y, b):
                yield 1+t


def logical(es, price, a, b):
    if a == b:
        yield (0, 0)
        return
    rest = [(x, y) for x, y in es if a != x and a != y]
    for x, y in es:
        if a == x or a == y:
            for d, t in logical(rest, price, x if y == a else y, b):
                for p in price[x, y]:
                    yield d+1, t+p


# Parallel choices 2 and 3 are mocked by K4-e. A fully closed
# example may contain other cycles. This test is for transit accounting.
E = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]
path_checks = 0
unequal = 0
for mask in range(1 << len(E)):
    prices = {}
    G = []
    for i, (x, y) in enumerate(E):
        if mask >> i & 1:
            u, v = 4+2*i, 5+2*i
            G.extend([(x, u), (x, v), (y, u), (y, v), (u, v)])
            prices[x, y] = (2, 3)
        else:
            G.append((x, y))
            prices[x, y] = (1,)
    for a in range(4):
        for b in range(a):
            Q = list(logical(E, prices, a, b))
            S = set(pairs(G, a, b))
            assert {t for d, t in Q} == S
            ell = min(d for d, t in Q)
            assert min(S) >= ell
            path_checks += 1
            unequal += min(S) != ell
    for u, v, w in ((0, 1, 3), (1, 2, 3), (2, 0, 1)):
        assert max(pairs(G, v, w)) <= max(pairs(G, u, v))+max(pairs(G, u, w))
print("physical terminal spectra", path_checks, "strictly longer minima", unequal)

# Check the strict hub slack, free-span contraction and seam charge.
constants = 0
for t in range(200, 10001):
    lam = F(t, 100)
    eta = 1/(1000*(1+lam)**2)
    sigma = 1/(100*(1+lam))
    assert 2*lam-3*lam*eta-eta-(lam-1)*(2+6*eta)>1
    assert (lam+sigma)/lam < 1+1/(2*(lam+1))
    assert F(1,4)+lam/(1+eta)-lam-2*eta > F(1,6)
    constants += 1
print("rational checks on lambda", constants)

# A seed interval plus independent extremal prices, with fixed connector
# costs. Compute the entire guaranteed price set via a bitset.
rng = Random(641227)
tests = hits = 0
for turns in (24, 50, 100):
    for _ in range(90):
        n = rng.randrange(3,19)
        lo, hi = rng.randrange(5,12), rng.randrange(13,26)
        lengths = ((1 << (hi-lo+1))-1) << lo
        loss = hi-2*lo-n
        lengths <<= n
        a, b = n+lo, n+hi
        for j in range(turns):
            x = rng.randrange(1, 7)
            y = rng.randrange(2*x+1, 2*x+9)
            lengths = (lengths << x) | (lengths << y)
            a += x
            b += y
            loss += y-2*x
        assert b-2*a == loss
        tests += 1
        if hi-lo+1 >= 14 and loss > 0:
            assert lengths == ((1 << (b-a+1))-1) << a
            q = 1 << (a-1).bit_length()
            assert q >= 4 and lengths >> q & 1
            hits += 1
assert 0 < hits < tests
print("independent sums", tests, "applicable full intervals and hits", hits)
