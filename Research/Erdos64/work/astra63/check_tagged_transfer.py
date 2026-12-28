"""Finite checks for the marked-footprint and junction transfers."""
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(641137)


def heights():
    n = 0
    for arms in product(range(1, 4), repeat=9):
        sites = [5*i for i in range(9)]
        for u in range(-2, 43):
            d = [abs(u-site)+arm for site, arm in zip(sites, arms)]
            assert max(Counter(d).values()) <= 2
            n += 1
        for i, arm in enumerate(arms):
            for h in range(1, arm+1):
                d = [abs(sites[i]-x)+h+a for x, a in zip(sites, arms)]
                d[i] = arm-h
                assert max(Counter(d).values()) <= 2
                n += 1
    assert 4*2 < 9
    print("Nine openings, entry and height configurations", n)
    # Five different heights on each branch through one actual site.
    for _ in range(1000):
        A, B = [rng.sample(range(1, 80), 5) for _ in range(2)]
        for inside in range(2):
            for dist in range(0, 21):
                opposite = (B,A)[inside]
                assert len({dist+x for x in opposite}) == 5
    print("Two branches at y, opposite-entry checks", 42000)


def minimal_sets():
    count = 0
    for _ in range(350):
        clauses = []
        for _ in range(rng.randint(4, 18)):
            support = frozenset(rng.sample(range(8), rng.randint(1, 5)))
            forbidden = frozenset(x for x in support if rng.randrange(2))
            clauses.append((support, forbidden))

        def violation(X):
            return next((S for S,F in clauses if X&S == F), None)
        brute = set()
        for k in range(5):
            for J in combinations(range(8), k):
                q = frozenset(J)
                if violation(q) is None and not any(p <= q for p in brute):
                    brute.add(q)
        generated = set()

        def visit(X):
            S = violation(X)
            if S is None:
                generated.add(X)
            elif len(X) < 4:
                for v in S-X:
                    visit(X | {v})
        visit(frozenset())
        assert brute == {x for x in generated if not any(y < x for y in generated)}
        count += len(brute)
    print("Minimal non-monotone finite name systems", 350, "minimal sets", count)


def all_paths(edges, source, target):
    stack = [(source, frozenset({source}), 0)]
    while stack:
        v, seen, cost = stack.pop()
        if v == target:
            yield cost
            continue
        for w, wt in edges[v].items():
            if w not in seen:
                stack.append((w, seen | {w}, cost+wt))


def link(edges, x, y, weight=1):
    assert x != y and y not in edges.get(x, {})
    edges.setdefault(x, {})[y] = weight
    edges.setdefault(y, {})[x] = weight


def chain(edges, u, v, length):
    assert length >= 1
    for _ in range(length-1):
        w = 1+max([u, v]+list(edges))
        link(edges, u, w)
        u = w
    link(edges, u, v)


def all_pairs_variable(G):
    q = 0
    for x, y in combinations(G, 2):
        lengths = set()
        for val in all_paths(G, x, y):
            lengths.add(val)
            if len(lengths) > 1:
                break
        assert len(lengths) >= 2, (x,y,lengths)
        q += 1
    return q


def fans():
    n = 0
    for count in range(7, 10):
        for spokes in (1, 2, 3):
            for i, j in product((1, 2, 3), repeat=2):
                G = {x: {} for x in range(count+1)}
                for x in range(count):
                    chain(G, x, count, spokes)
                    if x:
                        chain(G, x, x-1, 2*(i if x%2 else j))
                n += all_pairs_variable(G)
    print("Equal-spoke fan, literal variable pairs including subdivisions", n)
    n = 0
    for legs in product(range(1, 4), repeat=3):
        G = {x: {} for x in range(6)}
        for x in range(3):
            for i, cost in enumerate(legs):
                chain(G, x, 3+i, cost)
        n += all_pairs_variable(G)
    print("Subdivided three-hub / three-bridge templates, variable pairs", n)
    # A shared pair with two different price options copied twice.
    n = 0
    for a, b in combinations(range(2, 11), 2):
        G = {0: {}, 1: {}}
        for length in (a, b, a, b):
            chain(G, 0, 1, length)
        n += all_pairs_variable(G)
    print("Two prices twice, literal variable pairs", n)


def contacts():
    allowed = Counter()
    for n in range(1, 6):
        # all overlaps among closures of size at most 2
        for extra in product(range(n), repeat=n):
            S = [{i, j} for i,j in enumerate(extra)]
            if not all(S[k] <= S[i] for i in range(n) for k in S[i]):
                continue
            common = any(len([i for i in range(n) if j in S[i] and i != j]) >= 2
                         for j in range(n))
            full = [frozenset(s) for s in S if not any(s<t for t in S)]
            partition = sum(map(len, set(full))) == n
            assert partition == (not common)
            allowed["partition" if partition else "fan"] += 1
    print("Reflexive transitive role systems, no triple", dict(sorted(allowed.items())))
    for k in range(5):
        for _ in range(1000):
            L = [frozenset(t for t in range(k) if rng.randrange(3) == 0)
                 for _ in range(12)]
            while True:
                c = Counter(i for row in L for i in row)
                bad = next((i for i in c if c[i] < 3), None)
                if bad is None:
                    break
                L = [row for row in L if bad not in row]
            assert len(L) >= 4 and all(t >= 3 for t in c.values())
    print("Pruning underfull actual names", 5000)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    heights()
    minimal_sets()
    contacts()
    fans()
