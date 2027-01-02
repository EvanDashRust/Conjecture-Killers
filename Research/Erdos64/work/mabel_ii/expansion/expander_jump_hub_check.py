"""Finite controls for the four-jump and finite-hub arguments."""
from itertools import combinations, product
from math import gcd
from random import Random


def jump_cases():
    rng = Random(640327)
    total = 0
    for side, rev, g in product((0, 3), (True, False), (10000, 40000)):
        for _ in range(80):
            tips = [0]
            for j in range(4):
                a = (2*j+1)*g
                tips.extend([a, a+(1 if side == j else rng.randrange(100, 190))])
            # Either ordering within the two hub jumps. Non-nested order
            # gives an even shorter test using only the two same-family arcs.
            family = (1, 2, 5, 6) if side == 0 else (3, 4, 7, 8)
            if rev:
                route = [1, 6, 7, 4, 5, 2, 3, 8]
                arcs = {(1, 6), (2, 5), (3, 8), (4, 7)}
            else:
                a, b, c, d = family
                route = [a, c, b, d]
                arcs = {(a, c), (b, d)}
            # Verify all retained P intervals by closed integer endpoints.
            kept = [(0, tips[route[0]]), (tips[route[-1]], 9*g)]
            price = 0
            for u, v in zip(route, route[1:]):
                if tuple(sorted((u, v))) in arcs:
                    price += rng.randint(1, 7)
                else:
                    kept.append(tuple(sorted((tips[u], tips[v]))))
            assert len(route) == len(set(route))
            for (a, b), (c, d) in combinations(kept, 2):
                assert b < c or d < a
            saving = 9*g-price-sum(b-a for a, b in kept)
            assert 0 < saving < g
            total += 1
    print("Four-jump or direct reversals", total, "positive subgap savings")


def residue():
    total = 0
    for B in range(2, 10):
        for mask in range(1, 1 << B):
            A = [x+1 for x in range(B) if mask >> x & 1]
            q = gcd(*A)
            S = {0}
            for x in range(1, 2*B*B+1):
                if any(x-a in S for a in A):
                    S.add(x)
                if x >= B*B and x % q == 0:
                    assert x in S
                    total += 1
    print("Positive residue repairs", total, "integer targets")


def openings():
    count = 0
    for size in range(2, 8):
        hubs = range(size)
        names = list(combinations(hubs, 2))
        for pair in names:
            bill = names+[pair]
            assert len(set(bill)) < len(bill)
            for power in (16, 64, 256):
                i, j = bill.index(pair), len(names)
                def path(k):
                    x, y = bill[k]
                    return [x]+[(k, p) for p in range(power-1)]+[y]
                a, b = path(i), path(j)
                C = a[:-1]+b[:0:-1]
                assert len(C) == 2*power == len(set(C))
                count += 1
    print("Repeated actual hub pairs", count, "simple doubled powers")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    jump_cases()
    residue()
    openings()
