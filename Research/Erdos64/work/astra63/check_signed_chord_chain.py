"""Arithmetic tests for signed_chord_chain.md. Only the Python standard library."""
from itertools import combinations, product
from random import Random

rng = Random(645904)


def pairs():
    counted = 0
    for q in range(2, 11):
        groups = {}
        for a, b, c, d in product(range(1, q+1), repeat=4):
            if a+b-c-d == 2:
                groups.setdefault(a-c, []).append((a, b, c, d))
        for g in groups.values():
            for x, y in product(g, repeat=2):
                assert x[0]+y[1] == 2+x[2]+y[3]
                counted += 1
    return counted


def witness(q, even):
    while True:
        x, y, z = [rng.randint(1, q) for _ in range(3)]
        t = x+y-z-2
        if 1 <= t <= q and (not even or len({i % 2 for i in (x, y, z, t)}) == 1):
            return [x, y, z, t]


def intervals():
    tested = 0
    for case in range(900):
        q = rng.randint(4, 27)
        s = rng.randint(3, 55)
        pm = case % 3
        menus = [witness(q, pm != 0) for _ in range(15*q)]
        if pm == 1:
            menus.append([1, 2, q])
        if pm == 2:
            s += (sum(min(w) for w in menus)+s) % 2
        dp = 1 << s
        for w in menus:
            nxt = 0
            for t in w:
                nxt |= dp << t
            dp = nxt
        e = (2*q+1)*q
        lo = s+sum(min(w) for w in menus)+e
        hi = s+sum(max(w) for w in menus)-e
        for t in range(lo+lo % 2, hi+1, 2):
            assert dp >> t & 1
            tested += 1
    return tested


def stops():
    count = 0
    for _ in range(4000):
        q = rng.randint(2, 2500)
        p = 2*rng.randint(500*q*q, 1500*q*q)
        lengths = []
        for _ in range(3):
            first = rng.randint(100*q, 100*q*(2*q+2))
            threshold = p//2-12*q
            assert first < threshold
            lengths.append(threshold+rng.randrange(2*q+2))
        # Three-arm trees. The joining paths have length at most q before attachments.
        trees = [[rng.randint(1, q//2+1) for _ in range(3)] for t in range(2)]
        prices = [sum(lengths[x]+sum(w[x] for w in trees) for x in both)
                  for both in combinations(range(3), 2)]
        assert sum(prices) % 2 == 0
        assert all(p-24*q <= x <= p for x in prices)
        gap = min(p-x for x in prices if x % 2 == 0)
        assert gap % 2 == 0 and gap//2 <= (100*q-2*q-1)//2
        count += 1
    return count


print("ordered pairs", pairs())
print("even interval prices checked", intervals())
print("three-chain stops", stops())
