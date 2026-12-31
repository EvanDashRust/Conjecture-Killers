"""Finite sign and shadow tests for variable_reflections.md. Standard Python."""
from itertools import combinations, product
from random import Random


def dyadic(n):
    return n >= 4 and n & (n-1) == 0


def triples():
    n = 15
    tests = 0
    for mask in range(1 << (n-1)):
        f = [(mask >> i) & 1 for i in range(n)]
        for r, s, t in combinations(range(4, 11), 3):
            a, b, c = r+s-t, s+t-r, t+r-s
            if a < 0 or b >= n:
                continue
            assert (a+c, a+b, b+c) == (2*r, 2*s, 2*t)
            assert f[a] == f[b] or f[a] == f[c] or f[b] == f[c]
            assert (r-a, s-a, b-t) == (t-s, t-r, s-r)
            tests += 1
    print("binary word triples", tests)


def two_signs():
    rng = Random(637409)
    amount = pairs = transfers = 0
    for _ in range(1200):
        x = sorted(rng.sample(range(200), rng.randint(5, 65)))
        caps = {}
        for i in x:
            def ok(a):
                return not any(dyadic(a+b+i-j)
                               for j in caps for b in caps[j])
            powers = [p for p in (4, 8, 16, 32) if ok(p)]
            if not powers:
                continue
            candidates = [rng.choice(powers)]
            candidates += [a for a in rng.sample(range(1, 37), 4) if ok(a)]
            caps[i] = candidates
        primary = {i+a[0]: i for i, a in caps.items()}
        reverse = {i-a[0] for i, a in caps.items()}
        revfull = {i-b for i, a in caps.items() for b in a}
        assert len(primary) == len(reverse) == len(caps)
        for h in (128, 256):
            assert not (primary.keys() & {j+h for j in revfull})
        amount += len(caps)
        for i, costs in caps.items():
            for a in costs:
                k = primary.get(i+a)
                pairs += 1
                if k is None or k == i:
                    continue
                assert k > i
                for b in costs:
                    assert a+b == k-i+caps[k][0]+b
                    assert not dyadic(a+b)
                    transfers += 1
    assert transfers > 100
    print("served, tested, transferred", amount, pairs, transfers)


def involutions():
    tested = 0
    for d in (4, 8, 16):
        for x in product((0, 1), repeat=d-1):
            full = sum(a and b for a,b in zip(x, x[::-1]))
            empty = sum(not (a or b) for a,b in zip(x, x[::-1]))
            assert empty == d-1-2*sum(x)+full
            tested += 1
    print("involution tests including centers", tested)


if __name__ == "__main__":
    triples()
    two_signs()
    involutions()
