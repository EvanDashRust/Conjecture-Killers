"""Finite controls for shattering-based simultaneous layout choices."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import comb


def target(m,H):
    lower = 0
    r = 0
    while (lower + comb(m,r))*(m*H+1) < (1<<m):
        lower += comb(m,r)
        r += 1
    assert lower*(m*H+1)<(1<<m)<=(lower+comb(m,r))*(m*H+1)
    return r


def pair(delta, i, H):
    # Mix alignments so the two roles need not share a baseline.
    low = 0 if i%2 else H-abs(delta)
    return (low+max(delta,0), low+max(-delta,0))


def verify(ds, H, stats):
    m = len(ds)
    r = target(m,H)
    assert r > 0
    sums = [0]
    for d in ds:
        sums += [x+d for x in sums]
    fibers = defaultdict(list)
    for mask,cost in enumerate(sums):
        fibers[cost].append(mask)
    b = max(fibers,key=lambda cost:len(fibers[cost]))
    assert len(fibers[b])*(m*H+1) >= 1<<m
    for positions in combinations(range(m),r):
        I = sum(1<<j for j in positions)
        choices = {mask & I:mask for mask in fibers[b]}
        if len(choices)==1<<r:
            break
    else:
        raise AssertionError((ds,H,r))
    fixed = []
    for i,d in enumerate(ds):
        a,c = pair(d,i,H), pair(2-d,i+1,H)
        assert all(0<=v<=H for v in a+c)
        assert a[0]-a[1]+c[0]-c[1]==2
        fixed.append(c[::-1] if I>>i & 1 else a)
    B = sum(pair[1] for pair in fixed)
    actual = set()
    for proj,mask in choices.items():
        cost = sum(p[0] if mask >> i & 1 else p[1] for i,p in enumerate(fixed))
        assert cost == B+b-2*bin(proj).count('1')
        actual.add(cost)
    assert actual == set(range(B+b-2*r,B+b+1,2))
    stats['boxes'] += 1
    stats['subsets'] += 1 << m
    stats['terms'] += r+1
    stats['largest_r'] = max(r,stats['largest_r'])


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    for H,lo,hi in ((1,3,14),(2,4,12),(3,5,10),(4,5,8)):
        stats=Counter()
        for m in range(lo,hi+1):
            for ds in combinations_with_replacement(range(2-H,H+1),m):
                verify(ds,H,stats)
        print(f"H={H} m={lo}..{hi} {dict(stats)}")
    for m in range(48,1001):
        H = (1 << (m//16)) - 1
        r = (m+3)//4
        assert sum(comb(m,i) for i in range(r))*(m*H+1) < 1<<m
    print("All finite selection checks and 953 exact threshold spot checks passed.")


if __name__ == '__main__':
    main()
