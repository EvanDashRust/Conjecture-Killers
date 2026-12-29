"""Order and placement controls for guided_activations.md."""
from bisect import bisect_left
from itertools import combinations, permutations
from random import Random


def chain(q, sign):
    tails = []
    last = []
    prev = []
    for i,(x,y,*_) in enumerate(q):
        t = sign*y
        j = bisect_left(tails,t)
        prev.append(last[j-1] if j else -1)
        if j == len(tails):
            tails.append(t)
            last.append(i)
        else:
            tails[j] = t
            last[j] = i
    seq = []
    if last:
        i = last[-1]
        while i >= 0:
            seq.append(q[i])
            i = prev[i]
    return seq[::-1]


def trace(pairs):
    # Check all consecutive turns on both rails together.
    used = set()
    prev = -1
    for l,r in pairs:
        assert prev < l[0] < r[0]
        prev = r[0]
        a,b = sorted((l[1],r[1]))
        assert a < b
        for j in range(a,b+1):
            assert j not in used
            used.add(j)


def bins():
    count = 0
    for n in range(1,9):
        for perm in permutations(range(n)):
            q = [(i,y) for i,y in enumerate(perm)]
            # Smallest integer T compatible with the inversion test at
            # uniform rung price 2T-1.
            d = max([0]+[j-i+y-z for (i,y),(j,z) in combinations(q,2) if y>z])
            T = max(1,(d+5)//4)
            for parity in range(2):
                groups = {}
                for x,y in q:
                    k = x//(4*T+1)
                    if k%2 == parity:
                        groups.setdefault(k,[]).append((x,y))
                top = -1
                pairs = []
                for members in groups.values():
                    assert top < min(y for x,y in members)
                    top = max(y for x,y in members)
                    z = max((chain(members,1),chain(members,-1)), key=len)
                    assert len(z)**2 >= len(members)
                    pairs.extend(zip(z[::2], z[1::2]))
                trace(pairs)
            count += 1
    print("bin permutations",count)


def guided():
    rng = Random(732)
    originals = selected = tied = 0
    for _ in range(600):
        rungs = []
        guides = set()
        raw = set()
        center = 2100
        for cell in range(20):
            y = 10*cell+10
            k = rng.randint(1,4)
            for b in sorted(rng.sample([y-1,y,y,y+1],k)):
                center += rng.randint(100,2000)
                factor = rng.choice([1,4,16,64])
                guide = center,b,factor
                guides.add(guide)
                for x in range(center-rng.randint(0,factor),center+rng.randint(1,factor+1)):
                    t = rng.randint(factor, 2*factor)
                    w = x+rng.randint(-t,t)
                    rungs.append((x,y,t,w,guide))
                    raw.update(range(x-t,x+t+1))

        originals += len(rungs)
        keep = []
        for row in sorted(rungs,key=lambda z:-z[2]):
            if all(abs(row[0]-z[0]) > 16*z[2] for z in keep):
                keep.append(row)
        keep.sort()
        selected += len(keep)
        assert len(raw) <= 35*sum(z[2] for z in keep)
        for (x,y,t,w,(a,b,f)), (X,Y,T,W,(A,B,F)) in combinations(keep,2):
            # Every selected short arm/guide comparison used by the proof.
            for u,v,c in [(x,y,t),(a,b,f)]:
                for U,V,C in [(X,Y,T),(A,B,F)]:
                    if v > V:
                        assert U-u+v-V <= c+C
            assert w < W and y <= Y
        counts = {}
        buckets = [[] for _ in range(4)]
        for x,y,t,w,(a,b,f) in keep:
            assert abs(x-a) <= t and f <= t and abs(x-w)<=t
            index = counts.get(y,0)
            assert index < 4
            tied += int(index == 3)
            buckets[index].append((w,y))
            counts[y] = index+1
        for col in buckets:
            trace(zip(col[::2],col[1::2]))
    print("guided systems",600,"sites",originals,"retained",selected,"four-way ties",tied)


if __name__ == "__main__":
    assert __debug__
    bins()
    guided()
