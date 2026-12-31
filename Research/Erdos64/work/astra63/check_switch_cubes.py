"""Exhaust small marked double-occurrence words and test selected cubes."""
from collections import Counter
from itertools import combinations, product
from random import Random

counts = Counter()


def words(n):
    w = [-1]*(2*n)
    def visit(i):
        if i == n:
            yield tuple(w)
            return
        x = w.index(-1)
        w[x] = i
        for j in range(x+1, len(w)):
            if w[j] < 0:
                w[j] = i
                yield from visit(i+1)
                w[j] = -1
        w[x] = -1
    yield from visit(0)


def intervals(w):
    return sorted((w.index(i), len(w)-1-w[::-1].index(i), i) for i in set(w))


def matrix(w, diag):
    p = intervals(w)
    a = [(1 << i) & diag for i in range(len(p))]
    for (x,y,i),(z,t,j) in combinations(p,2):
        if z < y < t:
            a[i] |= 1 << j
            a[j] |= 1 << i
    return a


def rk(a, mask):
    basis = {}
    for i, row in enumerate(a):
        if (mask >> i) & 1:
            x = row & mask
            while x:
                bit = x & -x
                if bit not in basis:
                    basis[bit] = x
                    break
                x ^= basis[bit]
    return len(basis)


def circuits(w, diag, on):
    # Track the ring edges. Switching pairs incoming to incoming for bit 1.
    p = list(range(len(w)))
    def f(x):
        x %= len(w)
        while p[x] != x:
            x = p[x]
        return x
    def link(x, y):
        p[f(x)] = f(y)
    for x,y,i in intervals(w):
        if not (on >> i) & 1:
            link(x-1,x)
            link(y-1,y)
        elif (diag >> i) & 1:
            link(x-1,y-1)
            link(x,y)
        else:
            link(x-1,y)
            link(y-1,x)
    return len({f(i) for i in range(len(w))})

def homogeneous(w, diag, allsets):
    p = intervals(w)
    for d in (0, 1):
        q = [(x,y,i) for x,y,i in p if (diag >> i) & 1 == d]
        for kind in ("disjoint", "nested", "crossing"):
            def ok(x,y,u,v):
                return {"disjoint": y<u, "nested": v<y, "crossing": u<y<v}[kind]
            def get(old, rest):
                if old and (allsets or not rest):
                    yield [i for x,y,i in old]
                for k, (x,y,i) in enumerate(rest):
                    yield from get(old+[(x,y,i)], [b for b in rest[k+1:] if ok(x,y,b[0],b[1])])
            if allsets:
                for H in get([],q):
                    yield d, kind, H
            else:
                # Longest separated or monotonically ordered sublists at each cut.
                if not q:
                    continue
                if kind == "disjoint":
                    end = -1
                    H = []
                    for x,y,i in sorted(q,key=lambda t:t[1]):
                        if x > end:
                            H.append(i)
                            end = y
                    yield d, kind, H
                else:
                    best = []
                    for a,b,z in q:
                        Q = [(x,y,i) for x,y,i in q if x<=a<y]
                        T = []
                        for j,(x,y,i) in enumerate(Q):
                            prev = [T[k] for k in range(j) if ok(Q[k][0],Q[k][1],x,y)]
                            T.append(max(prev,key=len,default=[])+[i])
                        best = max([best,*T],key=len)
                    yield d,kind,best


def choose(a, d, kind, H):
    base = 0
    counts[kind+str(d)] += 1
    if kind != "crossing" and d:
        return base, [1 << i for i in H]
    if kind == "crossing":
        if not d:
            return base, [(1 << i)|(1 << j) for i,j in zip(H[::2],H[1::2])]
        pivot = H[0]
        base = 1 << pivot
        a = [row ^ (a[pivot] if row & base else 0) for row in a]
        H = H[1:]
        kind = "nested"
    assert rk(a, sum(1 << i for i in H)) == 0
    first, last = {}, {}
    for j in set(range(len(a))) - set(H):
        rows = [k for k,i in enumerate(H) if (a[j] >> i) & 1]
        if rows:
            if kind == "disjoint":
                assert len(rows) <= 2
            else:
                assert len(rows) == rows[-1]+1-rows[0]
            first[rows[0]] = j
            last[rows[-1]] = j
    assert max(len(first),len(last))*2 >= len(H)
    return base, [(1 << H[k])|(1 << j) for k,j in max((first,last),key=len).items()]


def test(w, diag, full):
    a = matrix(w,diag)
    n = len(a)
    mask = (1 << n)-1
    rank = rk(a,mask)
    assert circuits(w,diag,mask) == 1+n-rank
    counts["words"] += 1
    if rank != n:
        return
    counts["joint"] += 1
    best = 0
    for d,kind,H in homogeneous(w,diag,full):
        best = max(best,len(H))
        base, moves = choose(a,d,kind,H)
        assert len(moves)*2 >= len(H)-1
        union = base
        for u in moves:
            assert 1 <= u.bit_count() <= 2 and not u & union
            union |= u
        assert len(moves) < 18
        for bits in product((0,1),repeat=len(moves)):
            on = base+sum(v*bit for v,bit in zip(moves,bits))
            assert rk(a,on) == on.bit_count()
            assert circuits(w,diag,on) == 1
            counts["lifted"] += 1
    assert 2*best**3 >= n

for n in range(1,6):
    for w in words(n):
        for diag in range(1 << n):
            test(w,diag,True)
rng = Random(709080)
for _ in range(1200):
    n = rng.randrange(6,51)
    w = list(range(n))*2
    rng.shuffle(w)
    test(w,rng.randrange(1 << n),False)
for k,c in sorted(counts.items()):
    print(k,c)
