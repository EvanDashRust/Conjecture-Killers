"""Finite sanity checks for ScaledProjection.md and ScaledAggregate.md."""
from random import Random
from itertools import product, combinations
from collections import Counter


def thinning(rng):
    trials = 0
    for q in (1,2,4,8,16,32):
        for _ in range(200):
            d = rng.randrange(2, 50)
            labels = [i for i in range(d) for _ in range(rng.randrange(q,2*q))]
            rng.shuffle(labels)
            unused = set(range(len(labels)))
            keep = []
            while unused:
                tip = rng.choice(sorted(unused))
                keep.append(tip)
                removed = {j for j in unused if labels[j]==labels[tip] or
                           10*abs(j-tip)<=q}
                assert len(removed) <= 4*q
                unused.difference_update(removed)
            assert len({labels[t] for t in keep}) == len(keep)
            assert len(keep)*4*q >= len(labels)
            assert all(10*abs(i-j)>q for i,j in combinations(keep,2))
            trials += 1
    print("one-sided red thinning:",trials)


def occupied(rng):
    tested = 0
    for n in range(3,8):
        for x in combinations(range(12),n):
            r = 3
            for shift in range(r):
                pos = [z+shift for z in x]
                m = len(set(a//r for a in pos))
                for cut in range(n-1):
                    covered = pos[cut]-pos[0]+pos[-1]-pos[cut+1]
                    assert covered >= (m-4)*r
                    tested += 1
    print("occupied bins with one uncovered cut:",tested)


def anchors(rng):
    tested = 0
    for _ in range(200):
        k = rng.randrange(2,9)
        hits = []
        for j in range(rng.randint(3,12)):
            cols = rng.sample(range(k),rng.randint(2,k))
            weight = {c:rng.randint(0,9) for c in cols}
            anchor = min(cols,key=weight.get)
            assert 2*weight[anchor] <= sum(weight.values())
            hits.append((weight,anchor))
        possible = []
        for color in product((0,1),repeat=k):
            possible.append(sum(sum(v for x,v in w.items() if color[x])
                                for w,a in hits if not color[a]))
        assert max(possible)*8 >= sum(sum(w.values()) for w,a in hits)
        tested += 1
    print("mixed-tour anchors with all two-colorings:",tested)


def reference(rng):
    count = 0
    for _ in range(1000):
        b = rng.randint(1,200)
        K = max(100,b)
        r = 10**7*K**3
        q = 2**rng.randrange(6)
        h = 2*rng.randint(2,15)
        S=F=0
        for i in range(h):
            k = rng.randint(1,6)
            gaps = [100*b+rng.randrange(10000) for j in range(k)]
            if i%2==0:
                gaps[0] += q*r//10
            turns = [rng.randint(1,21*b) for j in range(k+1)]
            rev = rng.choice((True,False))
            c = sum(gaps)+sum(turns[:-1] if rev else turns[1:])
            S += c
            F += sum(gaps)+sum(turns[1:-1])+rng.randint(1,21*b)
        assert 20*S >= h*q*r
        assert abs(F-S) <= 100*b*h
        assert 100*K*abs(F-S)<=S
        count += 1
    print("red-blue alternating tours, coordinate error:",count)


if __name__ == '__main__':
    rng = Random(641919)
    thinning(rng)
    occupied(rng)
    anchors(rng)
    reference(rng)
