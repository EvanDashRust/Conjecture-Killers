"""Finite checks for logical_section_change and logical_polynomial_interval."""
from fractions import Fraction as F
from itertools import combinations
from random import Random


def component(n, present):
    seen = {0}
    while True:
        old = len(seen)
        for a, b in present:
            if max(a, b) < n and {a, b} & seen:
                seen.update((a, b))
        if len(seen) == old:
            return len(seen) == n


def star_test(n, edges):
    for key in range(1, 1 << n):
        inside = {i for i in range(n) if (key >> i) & 1}
        nbrs = set()
        for e in edges:
            if inside.intersection(e):
                nbrs.update(e)
        if len(nbrs-inside) < 3:
            return False
    return True


def covered(n, edges):
    # n is the base, n+1 and n+2 are old labels. Stop at the first label.
    used = set()

    def walk(x, path, visited):
        if x > n:
            used.update(path)
            return
        for e in edges:
            if x not in e:
                continue
            y = sum(e)-x
            if y not in visited:
                walk(y, path + (e,), visited | {y})
    walk(n, (), {n})
    return used


by_size = []
for n in range(1, 4):
    E = [e for e in combinations(range(n+3), 2) if e[0] < n]
    accepted = checks = 0
    for mask in range(1 << len(E)):
        es = {e for i, e in enumerate(E) if (mask >> i) & 1}
        if not component(n, es) or not star_test(n, es):
            continue
        assert covered(n, es) == es
        accepted += 1
        checks += len(es)
    by_size.append((n, accepted, checks))
print("branch sites, permitted layouts, covered edges", by_size)

# Exact margins at either extreme of the exponent choices.
ratios = [F(1, 2**j) for j in range(80)] + [F(1, 10**j) for j in range(1, 14)]
for alpha in ratios:
    small = min(F(1, 10**10), alpha/1000)
    assert (1-small)*(1-alpha/2) > 1-alpha
    assert (1-small)*(1+min(F(1, 10**8), alpha/200)) > 1
    gamma = min(F(1, 10**8), alpha/100)
    tau = min(F(5, 1000), alpha/4)
    assert gamma < F(1,20)*F(2,10000)
    assert gamma < F(1,20)*F(5,1000)
    assert gamma < (1-tau)/4
    assert 1+gamma+F(3,20)-F(2,5) < 1
    assert 1+gamma+F(1,4)-F(2,5) < 1
    assert 1-alpha+tau < 1
    assert gamma+F(1,20)*(tau-F(3,100)) < 0
    assert F(1,20)*F(408,100) < 1
print("rational parameter cases", len(ratios))

# Easiest realizations of the interval budget including paid routes.
# These are prices, not proposed examples of full slots.
rng = Random(642027)
J0 = 19
menus = [[1], [2, 5, 8], [4, 5, 14]]
for a, p in ((5, 30), (9, 35), (8, 50)):
    menus.append([1]+list(range(a, p+1)))
paid = minimum_checks = positive = 0
for _ in range(800):
    k = rng.randrange(1, 18)
    chosen = [rng.choice(menus) for _ in range(k)]
    little = sum(min(m) for m in chosen)
    big = sum(max(m) for m in chosen)
    assert 4*little <= big+4*J0*k
    minimum_checks += 1
    # Choose one fixed physical value on each small slot.
    lows = [max(m) if max(m)<=J0 else m[1] for m in chosen]
    losum = sum(lows)
    assert big-2*losum >= -J0*k
    bits = 1
    for m in chosen:
        shifted = 0
        for p in m:
            shifted |= bits << p
        bits = shifted
    assert (bits >> losum) == (1 << (big-losum+1))-1
    if big >= 2*losum and losum>=3:
        assert bits >> (1 << (losum-1).bit_length()) & 1
        positive += 1
    paid += 1
print("minimum estimates", minimum_checks, "route intervals", paid, "positive closures", positive)
