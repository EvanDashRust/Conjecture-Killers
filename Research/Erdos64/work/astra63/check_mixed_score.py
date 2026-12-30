"""Local tests for the mixed-score limit argument, no limiting claims."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random


def single_circuit(rungs):
    n = len(rungs)*2
    adjacency = {i: [] for i in range(n)}
    kept = [(i,(i+1)%n) for i in range(1,n,2)]
    for i,j in kept + rungs:
        adjacency[i].append(j)
        adjacency[j].append(i)
    assert all(len(L) == 2 for L in adjacency.values())
    S = {0}
    for _ in range(n):
        S.update(x for j in tuple(S) for x in adjacency[j])
    return len(S) == n


def heavy_hulls():
    # With 8 tips, drop 12,34,56,78 in 1-based indexing.
    assert single_circuit([(0,2),(1,3)])
    assert single_circuit([(0,5),(1,4),(2,7),(3,6)])
    tests = hits = 0
    for n in range(8,17):
        for j in range(4,n-3):
            for J in combinations(range(n),j):
                K = [z for z in range(n) if z not in J]
                tests += 1
                if max(K[1:-1]) < min(J[1:-1]):
                    continue
                # Two J and then two K, with corresponding target
                # order reversed in each of the later partner bins.
                assert J[1] < K[-2]
                sources = list(J[:2]) + K[-2:]
                targets = [n+1,n,n+3,n+2]
                order = sorted(sources+targets)
                assert single_circuit([(order.index(i),order.index(t))
                                       for i,t in zip(sources,targets)])
                hits += 1
    print("shared-bin orders, forced rethreadings", tests,hits)


def tests():
    rng = Random(539)
    counts = Counter()
    for _ in range(10000):
        h = rng.randrange(3,4000)
        D = 1 << rng.randrange(2,512)
        M = D * rng.randrange(1,10000)
        J = rng.randrange(1,100)
        c0 = rng.randrange(1,300)
        cden = rng.randrange(1,100)
        b = 4*(c0+J+1)*cden+1
        assert c0*M+J*M < Fraction(b*M,2*cden)
        assert Fraction(95,100)-Fraction(7,9) > Fraction(15,100)
        assert 2*(1-Fraction(95,100)) < 1-Fraction(1,100)
        # End cost at most 5T for each extension in the fixed-cap test.
        p = rng.randrange(4,10**22)
        R = rng.randrange(1,10**22)
        T = 8*h*R*p
        k = 161*h*R
        q = 200*h*R*k
        assert k*p > 4*5*T and q*p > 4*4*k*T
        counts["score and cap"] += 1
        x = rng.randrange(8,100)
        B = x
        d = x**4
        assert B+B*B < d//2
        counts["third arm"] += 1
    print(dict(counts))


def visibility():
    rng = Random(615643)
    checks = 0
    for r in range(1,21):
        margin = 100*(r+1)
        # May remove r+1 whole ranks touched by the selected link.
        # Other selected links do not remove near these sources.
        for _ in range(600):
            at = 3*margin
            dest = at + rng.randrange(margin,2*margin)
            far = 7*margin
            deleted = set(rng.sample(range(at-2*margin,at+2*margin),r+1))
            def pos(z):
                return z-sum(k<=z for k in deleted)
            assert min(pos(at),pos(far)-pos(at),pos(dest)-pos(at))-2 >= 6
            checks += 1
    print("post-deletion rank clearances", checks)


if __name__ == "__main__":
    heavy_hulls()
    tests()
    visibility()
