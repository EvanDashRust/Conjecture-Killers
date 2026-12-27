"""Small exact controls of the incidence rank and cancellation statements.
No graph-order search. Run with python -B check_capacity_stars.py
"""
from itertools import combinations, product
from fractions import Fraction
from collections import Counter
from math import comb, prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def rank(vs):
    base = {}
    for x in vs:
        while x:
            j = x.bit_length()-1
            if j not in base:
                base[j] = x
                break
            x ^= base[j]
    return len(base)


def mask(indices):
    return sum(1 << i for i in indices)


def transpose(B, n):
    return [tuple(i for i, S in enumerate(B) if a in S) for a in range(n)]


def bound(d):
    return d+1+int(d and not d % 2)


def labels(d):
    if d == 0:
        return [(0, Fraction(1))]
    n = d + (d % 2 == 0)
    k = (n+1)//2
    mass = Fraction(n, (n+1)*comb(n, k))
    return [(0, Fraction(1, n+1))] + [(mask(I) % (1 << d), mass)
                                      for I in combinations(range(n), k)]


def test_distribution():
    count = 0
    for d in range(15):
        P = labels(d)
        assert sum(w for _, w in P) == 1
        assert sum(w for x, w in P if not x) == Fraction(1, bound(d))
        for t in (1, 2):
            for S in combinations(range(d), t):
                q = mask(S)
                assert sum(w for x, w in P if (x & q).bit_count() % 2) == Fraction(1, 2)
                count += 1
    print("binary character means through degree 14", count)


def test_rank(B, n):
    # This incidence test does not require physical pair simplicity.
    A = transpose(B, n)
    h = [a for a, T in enumerate(A) if len(T) >= 4]
    assert h
    r = [i for i, S in enumerate(B) if len(S) >= 4]
    assert all(len(A[a]) == 3 for i in r for a in B[i])
    assert sum(len(B[i]) for i in r) == len(set(a for i in r for a in B[i]))
    assert sum(min(2, len(S)-1) for S in B) == 2*n-2
    R = [i for i in r if len(B[i]) == 4]
    C = [a for a, T in enumerate(A) if len(T) == 3 and set(T).isdisjoint(r)]
    Y = [i for i, T in enumerate(B) if i not in r and set(T).isdisjoint(h)]
    coords = [mask(set(T) & set(Y)) for T in A]
    old = [coords[a] for a in C]
    null = len(C)-rank(old)
    eta = 0
    for i in R:
        m = max(sum(rank(old + [coords[a] ^ coords[b]]) == rank(old)
                    for b in B[i]) for a in B[i])
        eta += min(2, m-1)
    tau = sum(len(A[a]) for a in h)-len(set().union(*(set(A[a]) for a in h)))
    assert tau+null+eta+2*(len(r)-len(R)) <= 2*len(h)-2
    outcomes = 0
    for omitted in product(*(B[i] for i in R)):
        rows = Y+R
        cols = C+[a for i, a0 in zip(R, omitted) for a in B[i] if a != a0]
        M = [mask(set(B[i]) & set(cols)) for i in rows]
        assert len(cols)-len(rows) == 2*(len(h)-1-len(r)+len(R))-tau
        assert rank(M) == len(rows)
        if len(rows) == len(cols):
            def match(j, occupied):
                if j == len(rows):
                    return 1
                avail = M[j] & ~occupied
                total = 0
                while avail:
                    u = avail & -avail
                    total += match(j+1, occupied | u)
                    avail ^= u
                return total
            assert match(0, 0) % 2
        outcomes += 1
    return outcomes


def control():
    # From the orientation control in terminal_comparison.md. This has squares,
    # but tests the abstract no-selection and rank conditions in both directions.
    masks = [40, 144, 240, 81, 44, 14, 134, 69]
    B = [tuple(i for i in range(8) if m >> i & 1) for m in masks]
    assert any(len(set(x) & set(y)) >= 2 for x, y in combinations(B, 2))
    trials = omissions = 0
    for U in [B, transpose(B, 8)]:
        for choices in product(*([()] + list(combinations(T, 2)) for T in U)):
            if not any(choices):
                continue
            d = [sum(i in part for part in choices) for i in range(8)]
            assert sum(1 <= x <= 2 for x in d) >= 2
            trials += 1
        omissions += test_rank(U, 8)
        A = transpose(U, 8)
        lhs = prod(2 if len(t) == 2 else 4 if len(t) == 3 else len(t) for t in U)
        for p in range(8):
            assert lhs <= prod(bound(len(t)) for i, t in enumerate(A) if i != p)
    print("abstract square-bearing example, tested selections", trials,
          "full-rank omission patterns", omissions)


def subspaces():
    # Test the blocker labels with one cheap converted branch by explicit
    # subspace enumeration in dimension 4 through 7.
    for d in range(4, 8):
        lines = [(a, b) for a, b in combinations(range(1, 1 << d), 2) if b < a ^ b]
        tests = []
        for a, b in lines:
            c = Counter((a >> i & 1, b >> i & 1) for i in range(d))
            if c[0, 0] <= 1 and max(c.values()) <= 2:
                tests.append(mask(j for j in range(1, 1 << d)
                                  if not ((a & j).bit_count() % 2 or
                                          (b & j).bit_count() % 2)))
        hard = 0
        for a, b in lines:
            collapse = any(t >> a & 1 and t >> b & 1 for t in tests)
            forbidden = all(v.bit_count() in (1, 2, 5, 6) for v in (a, b, a ^ b))
            assert collapse != forbidden
            hard += forbidden
        print("degree", d, "admissible probes", len(tests), "blocked triples", hard)


def zero_sums():
    # Dynamic list of the numbers of chosen nonzero symbols for each XOR.
    for l in range(3, 10):
        n = 1 << l
        state = [1] + [0]*(n-1)
        for x in range(1, n):
            state = [state[i] | (state[i ^ x] << 1) for i in range(n)]
        assert [k for k in range(n) if (state[0] >> k & 1) == 0] == [1, 2, n-3, n-2]
    print("zero-sum tag sets through 511 nonzero symbols")


for delta in range(31):
    for xi in range(delta+1):
        assert (1 << (delta+2))+1 >= delta+4
        assert (1 << (delta+2))+1-xi >= (1 << (delta-xi+2))+1
print("slack arithmetic through 30 units")
test_distribution()
control()
subspaces()
zero_sums()
print("all finite controls passed")
