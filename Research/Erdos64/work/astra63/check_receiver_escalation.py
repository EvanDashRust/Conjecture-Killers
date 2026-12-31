"""Finite checks of grouped projections and signed receiver trajectories."""
from itertools import combinations
from random import Random
from collections import Counter

rng = Random(6381022)
count = Counter()


def disjoint(A, B):
    return A[2] < B[1] or B[2] < A[1]


def trial():
    S = 1 << rng.randrange(3, 8)
    n = rng.randrange(40, 280)
    big = set(range(4))
    records = []
    for i in range(rng.randrange(10, 80)):
        a = rng.randrange(n)
        b = a + rng.randrange(1, S)
        z = rng.randrange(4, 15) if rng.randrange(6) else rng.randrange(4)
        # Each is one endpoint set and a closed interval.
        records.append((z, a, b, rng.choice(tuple(big))))
    used, joints = [], set()
    for z in sorted({r[0] for r in records} - big):
        hits = [q for q in records if q[0] == z and
                all(disjoint(q, r) for r in used)]
        pair = next(((a, b) for a, b in combinations(hits, 2)
                     if disjoint(a, b)), None)
        if pair:
            used.extend(pair)
            joints.add(z)
    assert all(disjoint(a,b) for a,b in combinations(used, 2))
    count["joined pairs"] += len(joints)
    selected = []
    for q in records:
        if q[0] in big | joints and all(disjoint(q,t) for t in selected):
            selected.append(q)
    for z in {r[0] for r in records}:
        left = [r for r in records if r[0] == z and
                all(disjoint(r,t) for t in selected + used)]
        if not left:
            continue
        assert z not in big | joints
        assert max(t[1] for t in left) <= min(t[2] for t in left)
        assert max(t[2] for t in left)-min(t[1] for t in left) < 2*S
        count["residual clusters"] += 1


def trajectories():
    p = [1 << (4*i+1) for i in range(rng.randrange(2,21))]
    d = [rng.randrange(v,2*v) for v in p]
    shifts = [1 << (4*b).bit_length() for b in d]
    x = [0]
    for i in range(len(p)-1):
        x.append(x[i]+p[i]+p[i+1]-shifts[i])
    for i,j in combinations(range(len(x)),2):
        full = x[j]-x[i]+p[i]+p[j]
        assert p[j] < full < 2*p[j]
        assert 2*(x[j]-x[i]) <= 3*d[j]
        assert 2*(x[j]-x[i])+1 <= 16*d[j]
    assert len({a+b for a,b in zip(x,p)}) == len(p)
    G = {a-b:i for i,(a,b) in enumerate(zip(x,p))}
    assert len(G) == len(p)
    for i in range(len(p)-1):
        assert G[x[i]+p[i]-shifts[i]] == i+1
        assert d[i+1] > 3*d[i]
        count["growth transitions"] += 1
    count["chains"] += 1


def test():
    for _ in range(4000):
        trial()
        trajectories()
    for k in sorted(count):
        print(k,count[k])


if __name__ == "__main__":
    test()
