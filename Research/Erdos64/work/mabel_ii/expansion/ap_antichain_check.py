"""Antichains, layer placements and actual alternating return paths."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random

rng = Random(640045)
stats = Counter()


def families(left, right):
    if left == right:
        yield []
        return
    for at in range(left+1, right, 2):
        for x in families(left+1, at):
            for y in families(at+1, right):
                yield [(left, at)] + x + y


def path(face, a, b, i, cost):
    middle = [(i, j) for j in range(1, cost)]
    if face:
        return [a] + middle + [b]
    return [b] + middle[::-1] + [a]


def test(M):
    n = len(M)
    gaps = [rng.randint(1, 3) for i in range(2*n)]
    coords = [sum(gaps[:i+1]) for i in range(2*n)]
    N = coords[-1] + 2
    R = [rng.randint(2, 10) for i in M]
    A = [coords[x] for x, y in M]
    B = [coords[y] for x, y in M]
    spans = [b-a for a, b in zip(A, B)]
    chains = [[j for j in range(n) if A[j] < A[i] < B[i] < B[j]]
              for i in range(n)]
    best = 0
    for mask in range(1 << n):
        S = [i for i in range(n) if mask >> i & 1]
        if any(set(chains[i]) & set(S) for i in S):
            continue
        best = max(best, sum(R[i] for i in S))
        P, old, at = [], set(), 0
        for i in sorted(S, key=A.__getitem__):
            assert at <= A[i]
            P += list(range(at, A[i]))
            P += path(True, A[i], B[i], i, R[i])
            old.update(range(A[i], B[i]+1))
            at = B[i]+1
        P += list(range(at, N))
        assert len(P) == len(set(P)) == N + sum(R[i]-spans[i] for i in S)
        assert len(old) == sum(spans[i]+1 for i in S)
        for j in range(n):
            assert (A[j] in old) == (B[j] in old)
        stats["closed antichain changes"] += 1
    w = []
    top = 101
    for i in range(n):
        # parents precede children
        w.append(rng.randint(0, top-sum(w[j] for j in chains[i])))
    F = [set() for _ in range(top)]
    for i in range(n):
        l = sum(w[j] for j in chains[i])
        for j in range(l, l+w[i]):
            assert not (set(chains[i]) & F[j])
            F[j].add(i)
    lhs = sum(R[i]*w[i] for i in range(n))
    assert lhs == sum(sum(R[i] for i in s) for s in F) <= best*top
    stats["integrated antichains"] += 1

    for S in sorted(set(1 << (p.bit_length()-1) for p in spans)):
        Psum = 0
        band = [i for i in range(n) if S <= spans[i] < 2*S]
        for shift in range(8*S):
            used = set()
            for gap in range(shift, N-1, 8*S):
                inside = sorted([i for i in band if A[i] <= gap < B[i]], key=A.__getitem__)
                if not inside:
                    continue
                p, target = [], 0
                for j, i in enumerate(inside):
                    assert gap-4*S+1 <= A[i] <= gap < B[i] <= gap+4*S
                    z = path(j % 2 == 0, A[i], B[i], i, R[i])
                    if p:
                        step = 1 if j % 2 == 0 else -1
                        p.extend(range(p[-1]+step, z[0], step))
                    p.extend(z)
                    target += R[i]
                assert len(p) == len(set(p)) and len(p)-1 >= target
                assert used.isdisjoint(p)
                used.update(p)
                Psum += target
                stats["nested alternating paths"] += 1
        assert Psum == sum(R[i]*spans[i] for i in band)
        stats["exact averages over middle gaps"] += 1


def density():
    for g in (2000, 4000, 10000, 100000):
        for parts in range(1, 11):
            for R in (parts*(g+1), 3*g*parts):
                extras = Fraction(3, 2)*(R-parts-Fraction(100*R, g))-parts-R
                assert extras >= Fraction(2, 5)*R
                stats["net extra images"] += 1


if __name__ == "__main__":
    for k in range(1, 8):
        for M in families(0, 2*k):
            test(M)
    density()
    assert stats["integrated antichains"] == 625
    for k, v in sorted(stats.items()):
        print(k, v)
