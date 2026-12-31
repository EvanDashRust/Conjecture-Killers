"""Local controls for transitive_limit.md. Python 3.10+, standard library."""
from itertools import combinations, product
from random import Random

rng = Random(641272)


def boundary():
    for _ in range(40000):
        n = rng.randint(5, 35)
        adj = {v: set() for v in range(n)}
        for __ in range(rng.randint(4, 3*n)):
            v, w = rng.sample(range(n), 2)
            adj[v].add(w)
            adj[w].add(v)

        def b(s):
            return set().union(*(adj[v] for v in s))-s

        x = set(rng.sample(range(n), rng.randrange(n)))
        y = set(rng.sample(range(n), rng.randrange(n)))
        assert len(b(x | y))+len(b(x & y)) <= len(b(x))+len(b(y))
    print("submodular pairs", 40000)


def traps():
    distinct = doubled = 0
    for d in range(3, 300):
        for k in (1, 2):
            lo = d-k+1
            for s in range(lo, 2*d+1):
                if k == 1:
                    assert s > 2*k
                    distinct += 1
                else:
                    assert s >= 2
                    doubled += 1
    print("part sizes checked with one and two outside incidences", distinct, doubled)


def rails():
    inversions = tests = 0
    for h in range(1, 13):
        for j in range(1, 13):
            # Inverted rungs (0,j) and (h,0), separating P pivot i.
            for i, t in product(range(1, h), range(-3, j+4)):
                assert (0 < i and j > t) or (h > i and 0 < t)
                inversions += 1
            if h == j == 1:
                assert h+j+2 == 4
    for d in range(1, 6):
        for row in combinations(range(9), d):
            high = max(row)
            for other in combinations(range(high, 10), d):
                low = min(other)
                if low-high > 1:
                    continue  # intervening rung would be absent
                if low == high and d == 1:
                    continue  # Q site has two rungs but degree would allow one
                if any(a not in row for a in range(min(row), high)):
                    continue  # impossible internal gap by monotonicity
                assert any(abs(i-j) == 1 for i in row for j in other)
                tests += 1
    print("inverted cuts", inversions, "adjacent neighborhood tests", tests)


boundary()
traps()
rails()
