"""Finite controls on the ordinary and weighted linkage arguments.

This checks the suffix recurrence, endpoint conventions, shifted
contacts on their own bypass, and weighted inversion ranks. It does
not test any graph-order conjecture.
"""
from itertools import product
from collections import Counter
from random import Random


def online():
    rng = Random(2713)
    cnt = 0
    for _ in range(8000):
        U = set()
        V = set()
        W = set()
        a = 0
        accumulated = set()
        for _ in range(rng.randrange(1, 22)):
            s = rng.randint(-30, 100)
            a += s
            D = {rng.randrange(-30, 120) for i in range(rng.randrange(0, 8))}
            A = {d-a for d in D}
            accumulated |= D
            prev = len(W-U)
            W = {v-s for v in W} | A
            nextU = U | {v-s for v in V} | A
            assert len(W-nextU) <= prev + len(U-V)
            U, V = nextU, U
            assert W == {v-a for v in accumulated}
            assert len(accumulated) <= 2*len(U)
            cnt += 1
    return cnt


def covers(n):
    def extend(rows):
        if rows and rows[-1][1] == n:
            yield rows
            return
        a, b = rows[-1] if rows else (-1, 1)
        for c in range(max(a+1, rows[-2][1] if len(rows)>=2 else 0), b):
            for d in range(b+1, n+1):
                yield from extend(rows+[(c,d)])
    return extend([])


def correction(n, rows, count):
    m = len(rows)
    tracks = []
    count["covers"] += 1
    for parity in range(2):
        seq = [0]
        for i in range(parity,m,2):
            a,b = rows[i]
            seq.extend(range(seq[-1]+1, a+1))
            seq.extend([-1-i,b])
        seq.extend(range(seq[-1]+1, n+1))
        tracks.append(seq)
    assert set(tracks[0]) & set(tracks[1]) == {0,n}
    markers = set(v for e in rows for v in e)
    savings = [b-a-2 for a,b in rows]

    def attach(x):
        j = next(i for i,(_,b) in enumerate(rows) if x < b)
        if j+1<m and rows[j+1][0]<x:
            t = rows[j+1][0]
        else:
            t = x
        track = (j+1)%2
        assert t in tracks[track]
        return j,track,t,list(range(t,x+1))

    for x in range(1,n):
        j,pt,t,stub = attach(x)
        if x in markers:
            count["endpoint assignments"] += 1
        if j+1<m and x == rows[j+1][0]:
            count["own bypass"] += 1
        T = tracks[pt]
        U = tracks[1-pt]
        left = T[:T.index(t)]+stub
        p = rows[j][1]
        end = U.index(p)
        for r in range(j,m,2):
            stop = rows[r][1]
            for mask in range(1 << max(0,r-j-1)):
                if mask & (mask<<1):
                    continue
                sel = [i for i in range(j+2,r+1) if mask >> (i-j-2) & 1]
                new = U[:end+1]
                for i in sel:
                    a,b = rows[i]
                    assert a >= new[-1]
                    new.extend(range(new[-1]+1,a+1))
                    new.extend([-1-i,b])
                new.extend(range(new[-1]+1,stop+1))
                before = len(new)-1
                new.extend(U[U.index(stop)+1:])
                assert len(new)==len(set(new))
                assert set(left) & set(new) == {0}
                assert len(left)-1+before == x+stop-sum(savings[:j+1])-sum(savings[i] for i in sel)
                count["suffix choices"] += 1
                for guard in range(1,x):
                    jj,pg,z,st=attach(guard)
                    if z==t:
                        assert any(a < guard < x < b for a,b in rows)
                        continue
                    if pg==pt:
                        assert T.index(z)<T.index(t)
                        route = st[::-1][:-1]+T[T.index(z):T.index(t)]+stub
                        assert len(route)==len(set(route))
                        assert not set(route)&set(new)
                        count["shared moving track"] += 1
                    else:
                        assert z in new
                        route=st[::-1][:-1]+new[new.index(z):]
                        assert len(route)==len(set(route))
                        assert not set(route)&set(left)
                        count["crossed moving track"] += 1
                for l,(_,b) in enumerate(rows):
                    if b>=x:
                        continue
                    g=-1-l
                    if l%2==pt:
                        assert g in left
                        assert not set(left[left.index(g):]) & set(new)
                    else:
                        assert g in new
                        assert not set(new[new.index(g):]) & set(left)
                    count["guard in bypass"] += 1
                for l in range(pt,m,2):
                    if rows[l][0] <= stop or l<=r:
                        continue
                    # Future guard enters from own bypass at its far pole.
                    D = T[T.index(rows[l][1]):]
                    assert len(set(D[:-1]) & set(new))==0
                    count["future guard"] += 1



def ranks():
    rng = Random(791)
    cnt = 0
    for _ in range(2000):
        n = rng.randrange(2, 30)
        weights = [rng.randrange(1, 18) for i in range(n)]
        y = [rng.randrange(15) for i in range(n)]
        active = {i for i in range(n) for j in range(n) if (i-j)*(y[i]-y[j])<0}
        if not active:
            continue
        X = [i for i in range(n) if i in active for j in range(weights[i])]
        Y = sorted(range(len(X)),key=lambda r:y[X[r]])
        pos = [None]*len(X)
        for j,x in enumerate(Y):
            pos[x]=j
        d=max(abs(x-j) for x,j in enumerate(pos))
        assert d>0
        assert all(weights[i]<=d for i in active)
        if max(j-x for x,j in enumerate(pos))<d:
            pos=[len(X)-1-j for j in reversed(pos)]
            X=X[::-1]
        a=next(x for x,j in enumerate(pos) if j-x==d)
        choices=[x for x,j in enumerate(pos) if x>a and j<a+d][:d]
        assert len(choices)==d
        mates={X[x] for x in choices}
        assert sum(weights[i] for i in mates)>=d
        assert all((X[a]-i)*(y[X[a]]-y[i])<0 for i in mates)
        for x in range(len(X)):
            if X[x] in mates or X[x]==X[a]:
                assert a-2*d<=x<=a+3*d and a-2*d<=pos[x]<=a+3*d
        cnt+=1
    return cnt


if __name__=="__main__":
    print("online steps",online())
    print("weighted displacements",ranks())
    count=Counter()
    for n in range(2,11):
        for rows in covers(n):
            correction(n,rows,count)
    for key,val in count.items():
        print(key,val)
