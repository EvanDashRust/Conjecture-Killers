"""FinitePuncture and AdditivePuncture. Integer bounds and two independent spends."""
from collections import Counter
from random import Random
from itertools import product

rng = Random(649335)
out = Counter()
c = 10**800


def data(k):
    l = 10**120 * (k+2)**134
    p = 10**400 * k**300
    q = 10*(l+k+10)*(p+1)
    a = 8*q*q+8
    lam = 1+8*a+16*a*a
    h = 4+(lam-1).bit_length()
    assert l <= 10**185*k**134 and q <= 10**523*(k+2)**434
    assert a <= 10**1048*(k+2)**868 and lam <= 10**2100*(k+2)**1736
    assert h <= 20000*(k+1)
    assert k*(3*p+3) < q and l*p < q
    assert 1000*(5+lam)*k*q <= 10**2700*(k+2)**2171
    return l, p, q, lam, h


_, _, q0, lam0, _ = data(1)
assert 1000*q0 <= c and lam0 < 10**2930
for k in list(range(2, 100))+[10**6, 10**12, 10**40]:
    _, _, _, lam, h = data(k)
    for j in sorted({2, 1+(k//2), k}):
        d = 10**1200*((k+1)*j**3+j**298)
        m = 100*j*j*d
        assert 4*j*c*(data(j)[0]+j+1+2*h+8) <= d
        assert 2*j*(d+4*c) <= m
        assert 100*c*(9+lam0)+m < 10**4000*k**300
        if j >= 3:
            for a in (3, 5, 298, 300):
                assert j*((j-1)**a+2**a) <= (j-1)*j**a
        out['budget_rows'] += 1


def parts(n, cap, lo=1):
    yield ()
    for r in range(lo, min(n, cap)+1):
        for sub in parts(n-r, cap, r):
            yield (r,)+sub


for j in range(2, 23):
    for r in parts(j-1, j-2):
        for a in (3, 5, 298, 300):
            assert j*sum((v+1)**a for v in r) <= (j-1)*j**a
            out['partial_partitions'] += 1

# Normalize unit mass to lam, including very small marks.
for lam in [1, 2, 3, 7, 31, 2**130-9, 10**600]:
    for initial in [0, 1, lam-1, lam, 3*lam+2, 10**30*lam]:
        h = 4+(lam-1).bit_length()
        for _ in range(75):
            w = initial
            spent = discard = steps = 0
            for i in range(rng.randrange(1, 120)):
                if w == 0:
                    break
                flank = rng.choice([0, rng.randrange(w+1)])
                spent += flank
                w -= flank
                steps += 1
                if not w:
                    break
                x = rng.choice([w//2, rng.randrange(w+1)])
                keep = min(x, w-x)
                if w > lam:
                    discard += w-keep
                w = keep
            assert spent+discard+w <= initial
            assert lam*steps <= 2*discard+lam*(h+1)
            out['fork_mass_traces'] += 1

# Explicit menus. Realize saturation by translation with one serial piece,
# give another independent branch the full set or a proper subset.
for n in range(2, 31):
    for _ in range(85):
        g = {1+x for x in rng.sample(range(1000), n)}
        flanks = [rng.randrange(10**6) for _ in range(10)]
        f = {v+sum(flanks) for v in g}
        sibling = set(rng.sample(sorted(f), rng.randint(1, n)))
        parent = f | sibling
        assert parent == f and max(parent)-min(parent) == max(g)-min(g)
        assert max(parent) <= max(g)-min(g)+min(sibling)
        # Paying at the primitive g alone is enough for the first term.
        out['separate_routes'] += 1
        out['second_saturation'] += sibling == f

# Directly test the union-of-translates estimate of FinitePuncture section 4.
for _ in range(2000):
    q = rng.randint(1, 200)
    a = [0]
    for _ in range(rng.randint(1, 40)):
        a.append(a[-1]+rng.randrange(4*q+1))
    available = {i+rng.randint(1, q) for i in a}
    assert a[-1] <= 5*len(available)*q
    out['unary_intervals'] += 1
print(dict(sorted(out.items())))
