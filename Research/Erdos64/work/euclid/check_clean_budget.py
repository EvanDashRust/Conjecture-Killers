"""Finite arithmetic screens in the two simultaneous inductions."""
from math import isqrt
from collections import Counter
from itertools import product
from random import Random
import networkx as nx

counts = Counter()
rng = Random(649326)


def part(n, least=1):
    if n == 0:
        yield ()
    for i in range(least, n+1):
        for rest in part(n-i, i):
            yield (i,)+rest


for k in range(2, 25):
    for increments in part(k-1):
        if max(increments) >= k-1:
            continue
        for a in (118, 120, 298, 300):
            assert sum((r+1)**a for r in increments) <= (k-1)**a+2**a
            counts["cardinality_sums"] += 1

for k in list(range(2, 81))+[100, 1000, 10**10]:
    base = 10**200
    m, d = base*k**120, base*k**118
    k0 = k+10
    pay = 10**80*k0**60
    for b in (118, 120):
        mass = base*k**b
        extra = base*2**b*(k >= 3)+pay+3*k
        assert 4*k*(extra*k0**5+2*m) <= mass*k0**5
        assert k*base*(k-1)**b <= (k-1)*mass
    h = isqrt(10**24*2*m)+1
    assert 4*k*(6*h+20) < d
    assert 1000*h < d-6
    assert 2*k*d <= m
    for e in [0, 1, 2, 3, 4, 9, 50, 100, 10**8, 10**32]:
        K = k+e+20
        A = 10**400*(e+1)**150
        bound = A*k**300
        guard = bound//(k*k)
        for a in (298, 300):
            s = 10**90*K**100+10**12*k*(e+2)**3
            s += A*2**a*(k >= 3)
            assert 4*k*(s*K**5+2*bound) <= A*k**a*K**5
        assert (e+4)*2*10**12*(e+2)**3*8*k < guard
        assert 300*k**3 < guard//3
        counts["budget_rows"] += 1

# Real saturation on small rigid representatives. Vary a child list, check
# the translation, then evaluate the route outside and the bypass.
for n in range(4, 9):
    g = nx.wheel_graph(n)
    for x, y in g.edges():
        t = g.copy()
        t.remove_edge(x, y)
        paths = [[tuple(sorted(pair)) for pair in zip(p, p[1:])]
                 for p in nx.all_simple_paths(t, x, y)]
        for f in sorted({e for p in paths for e in p}):
            for _ in range(2):
                weights = {e: rng.randint(1, 3) for p in paths for e in p}
                # Make some constant remainders possible on K4 diagonals.
                if n == 4:
                    weights = dict.fromkeys(weights, 1)
                options = (1, 2, 6)
                if n == 5 and (x, y) == (0, 1) and f == (0, 3):
                    weights = {e: 2 if 0 in e else 1 for e in weights}
                    options = (1, 3, 6)
                ext = {sum(weights[e] for e in p if e != f) for p in paths if f in p}
                bypass = {sum(weights[e] for e in p) for p in paths if f not in p}
                assert ext and bypass
                nominal = bypass | {a+1 for a in ext}
                original = bypass | {a+b for a, b in product(ext, options)}
                if len(ext) == 1:
                    counts["constant_remainders"] += 1
                    assert len(nominal) <= len(original)+1
                if len(original) == 3:
                    counts["saturated"] += 1
                    assert len(ext) == 1
                counts["nominal"] += 1
for k in sorted(counts):
    print(k, counts[k])
assert counts["saturated"]
