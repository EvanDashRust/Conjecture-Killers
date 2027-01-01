"""Finite rail checks. Each test expands the selected passages through their
own interior vertices and requires a connected simple cycle. No timing, LP
or floating point assumptions. The estimates on large graphs are in the notes.
"""
from collections import Counter
from itertools import combinations, product, permutations
from random import Random


def check_cycle(links, rungs, y, widths=None):
    # First rail uses the index, second rail its negative complement.
    # Thread private interior sites through every selected rung.
    nbr = {}
    def edge(a, b):
        assert a != b and b not in nbr.get(a, [])
        nbr.setdefault(a, []).append(b)
        nbr.setdefault(b, []).append(a)
    for a, b in links:
        assert (a >= 0) == (b >= 0)
        for x in range(min(a,b), max(a,b)):
            edge(x, x+1)
    assert len(set(rungs)) == len(rungs)
    for i in rungs:
        path = [i] + [(i,j) for j in range(1, 2 if widths is None else widths[i])] + [~y[i]]
        for a,b in zip(path, path[1:]):
            edge(a,b)
    assert all(len(row) == 2 for row in nbr.values())
    start = rungs[0]
    prev, u = None, start
    seen = set()
    while u not in seen:
        seen.add(u)
        a,b = nbr[u]
        prev,u = u, (b if a == prev else a)
    assert u == start and seen == set(nbr)


def four_and_order():
    lifted = 0
    for y in product(range(6),repeat=4):
        i,j = sorted(range(2),key=y.__getitem__)
        k,l = sorted(range(2,4),key=y.__getitem__)
        if max(y[i],y[k]) < min(y[j],y[l]):
            for widths in product([2,3],repeat=4):
                check_cycle([(0,1),(2,3),(~y[i],~y[k]),(~y[j],~y[l])],
                            [0,1,2,3],y,widths)
                lifted += 1
    print("Four-rung simple lifts with all independent lengths", lifted)
    tested = survive = tight = 0
    for n in range(4,10):
        for y in product(range(4),repeat=n):
            tested += 1
            # A binary word admits two ordered pairs crossing a threshold
            # iff it admits two disjoint adjacent changes at that threshold.
            if any(len({u>q for u in y}) > 1 and
                   next(i for i in range(n) if (y[i]>q)!=(y[0]>q)) <
                   max(i for i in range(n) if (y[i]>q)!=(y[-1]>q))
                   for q in range(3)):
                continue
            survive += 1
            assert all(max(min(y[i],y[j]),min(y[k],y[l])) >=
                       min(max(y[i],y[j]),max(y[k],y[l]))
                       for i,j,k,l in combinations(range(n),4))
            def monotone(z):
                return list(z) in [sorted(z),sorted(z, reverse=True)]
            if not any(monotone(y[:i]+y[i+1:]) for i in range(n)):
                tight += 1
            # In fact any single occurrence of each extreme may be removed.
            for lo in [i for i in range(n) if y[i]==min(y)]:
                for hi in [i for i in range(n) if y[i]==max(y) and i!=lo]:
                    assert monotone([v for i,v in enumerate(y) if i not in (lo,hi)])
    assert tight > 0
    print("Words checked", tested, "surviving", survive, "needing two deletions", tight)


def blocks(y, indices):
    if not indices:
        return [], []
    by_y = sorted(indices, key=y.__getitem__)
    delta = [by_y.index(i)-k for k,i in enumerate(indices)]
    d = max(map(abs,delta))
    if d == 0:
        return [], indices
    u = next(k for k,t in enumerate(delta) if abs(t) == d)
    f = indices[u]
    choices = (indices[u+1:] if delta[u]>0 else indices[:u][::-1])
    partners = [i for i in choices if (i-f)*(y[i]-y[f])<0][:d]
    assert len(partners)==d
    rem = indices[max(0,u-4*d-1):u+4*d+2]
    assert set(partners+[f]) <= set(rem) and len(rem)<=11*d
    b1, left = blocks(y,indices[:max(0,u-4*d-1)])
    b2, right = blocks(y,indices[u+4*d+2:])
    return b1+[(f,partners)]+b2, left+right


def cycle_blocks(y, prices, stats):
    # The two guard sites can tie with a contact in the first/last block.
    y = (min(y),) + tuple(y) + (max(y),)
    n = len(y)-2
    b, leftover = blocks(y,list(range(1,n+1)))
    assert all(y[i]<=y[j] for i,j in zip(leftover,leftover[1:]))
    assert n-len(leftover)<=11*sum(len(partners) for _,partners in b)
    ranges = [[f]+a for f,a in b]
    for left, right in zip(ranges,ranges[1:]):
        assert max(left)<min(right)
        assert max(map(y.__getitem__,left))<=min(map(y.__getitem__,right))
    if not b:
        return
    stats['lifts'] += 1
    stats['max_blocks'] = max(stats['max_blocks'],len(b))
    xi,yi = 0,y[0]
    links = []
    rungs = [0,n+1]
    guard_load = Counter()
    ranges.extend([[n+1],[0]])
    paid = 0
    for k,(f,a) in enumerate(b):
        after = f<a[0]
        g = ranges[k+1 if after else (k-1 if k else -1)][0]
        assert all(min(f,g)<i<max(f,g) for i in a)
        assert all(y[i]<min(y[f],y[g]) if after else y[i]>max(y[f],y[g])
                   for i in a)
        guard_load[g]+=1
        j = max(a,key=prices.__getitem__)
        h = a+[f,g]
        paid += (max(h)-min(h)+max(y[i] for i in h)-min(y[i] for i in h)
                 + prices[j]+prices[f]+prices[g])
        early,late = sorted([j,f])
        assert xi<early<late and yi<=y[late]<y[early]
        if yi == y[late]:
            stats['shared'] += 1
        links.extend([(xi,early),(~yi,~y[late])])
        xi,yi = late,y[early]
        rungs.extend([f,j])
        stats['blocks']+=1
        stats['right' if after else 'left']+=1
    links.extend([(xi,n+1),(~yi,~y[-1])])
    assert max(guard_load.values())<=2
    assert paid<=3*(n+1+y[-1]-y[0]+sum(prices[i] for i in rungs))
    check_cycle(links,rungs,y)
    if len(b)>=2:
        stats['multiple']+=1


def inversions():
    stats = Counter()
    rng = Random(193081)
    for n in range(2,9):
        p = [3,9,2,8,7,11,12,3,4,5]
        for y in permutations(range(n)):
            cycle_blocks(y,p,stats)
        for y in product(range(3),repeat=n):
            cycle_blocks(y,p,stats)
    for _ in range(6000):
        n = rng.randrange(9,160)
        p = [rng.randrange(2,50) for i in range(n+2)]
        y = sorted(rng.randrange(1,n//2+1) for i in range(n))
        w = rng.choice([2,3,4,5,n])
        for k in range(0,n,w):
            y[k:k+w] = rng.sample(y[k:k+w],len(y[k:k+w]))
        cycle_blocks(y,p,stats)
    for k in ['lifts','shared','multiple','left','right']:
        assert stats[k]>0
    print("Inversion and independent closing tests",dict(sorted(stats.items())))


def shortcut_brackets():
    # Scale by 1000 to test adjacent powers, interval placements, and the
    # maximum allowed step. All edge prices in this test are ordinary integers.
    count = 0
    rng = Random(2233789)
    for _ in range(4000):
        w = rng.randint(10000,10**7)
        width = rng.randint(10,w//100)
        s = rng.randint(0,w//100)
        upper = w+s
        steps = []
        while upper*10 > 4*w:
            step = rng.randint(max(1,width//2),width)
            steps.append(step)
            upper -= step
        assert upper*10<=4*w
        p = 1<<((4*w//5).bit_length()-1)
        assert 4*w<10*p<=8*w
        x = w+s
        hit = False
        for d in steps:
            hit |= x-width<=p<=x
            x -= d
        assert hit or x-width<=p<=x
        count += 1
    print("Exact shortcut sweeps",count)


if __name__ == "__main__":
    assert __debug__
    four_and_order()
    inversions()
    shortcut_brackets()
