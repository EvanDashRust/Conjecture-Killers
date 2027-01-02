"""Whole-menu reflection, label splitting and band controls."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random


rng = Random(20270103)
stats = Counter()


def power(x):
    return x >= 4 and x & (x-1) == 0


def certified(A):
    return {a for a in A if any(power(a+b) for b in A)}


for n in range(1,14):
    for mask in range(1 << n):
        A = {i+1 for i in range(n) if (mask >> i)&1}
        C = certified(A)
        assert 2*len(A-C) <= n+1
        stats["self-complement prefix bounds"] += 1


for _ in range(1200):
    R = 2**rng.randint(4,7)
    t = rng.randint(1,R//8)
    D = rng.choice([R,2*R])
    s = D-t
    h = 3*R//2
    A = {i for i in range(1,h+1) if rng.randrange(3)==0}
    B = {i for i in range(1,h+1) if s-i not in A and rng.randrange(2)}
    if not A or not B:
        continue
    a,b = max(A),max(B)
    if not (1<=s-a<=b and 1<=s-b<=a):
        continue
    E2 = max(0,a-2*len(A),b-2*len(B))
    paid = sum(x not in A and s-x not in B for x in range(s-b,a+1))
    assert paid == a+b-s+1-len({x for x in A if x>=s-b})-len({x for x in B if x>=s-a})
    assert paid <= E2+len(certified(A))+len(certified(B))+1
    stats["two different terminal windows"] += 1


for _ in range(3000):
    l = 1 << rng.randint(1,8)
    d = 16*l+rng.randint(12*l,100*l)
    width = 0
    groups = []
    for _ in range(7):
        n = rng.randint(l,2*l-1)
        groups.append((d+width,d+width+n))
        width += n+1
    assert width <= d/2
    b,c,f = [rng.randint(*groups[j]) for j in (0,3,6)]
    a,e = 0,d+d//2+d
    x = [a-b-c+f,c-f,b-f,b-c,c+f-b-e]
    assert max(x)<=-2*l
    assert x[0] <= -d/2 and x[-1] <= -d/2
    assert min(x)>=a-e
    stats["upper target groupings"] += 1


for p in range(2,92):
    for a in range(1,p):
        for b in range(a+1,p+1):
            w = b-a
            D = 4
            while 4*D < 4*a+w:
                D *= 2
            # Bounded-width exceptions if the first allowable power is 4.
            if 4*a+w < 8:
                continue
            assert 4*D <= 4*(p+b)-w
            assert 4*(min(p,D-a)-max(0,D-b))>=w
            stats["true price reflection overlaps"] += 1


for _ in range(600):
    D = rng.choice([8,16,32])
    k = rng.randint(2,6)
    sites = sorted(rng.sample(range(0,D),min(D,12)))
    center = {pair:rng.choice(sites) for pair in combinations(range(k),2)}
    A = defaultdict(list)
    intervals = defaultdict(set)
    menu = [(i,x,Q) for i in sites for x in range(1,D+1)
                         for Q in rng.sample(range(k),2)]
    rng.shuffle(menu)
    for i,x,Q in menu:
        if len(A[i])>=4:
            continue
        touched = set()
        ok = True
        for j in sites:
            if i==j:
                continue
            for y,P in A[j]:
                if x+y+abs(j-i)!=D:
                    continue
                u,v=sorted((i,j))
                pair=tuple(sorted((P,Q)))
                if P==Q or not u<=center[pair]<=v:
                    ok = False
                    break
                touched.add((pair,u,v))
        if ok:
            A[i].append((x,Q))
            for pair,u,v in touched:
                intervals[pair].add((u,v))
    points = set()
    for values in intervals.values():
        p = max(u for u,v in values)
        assert p<=min(v for u,v in values)
        points.add(p)
        stats["common cut points"] += 1
    images=set()
    for i in sites:
        if i in points:
            continue
        part = sum(u<i for u in points)
        B = {x for x,Q in A[i]}
        for x in B:
            if D-x in B:
                assert (part,i+x) not in images
                images.add((part,i+x))
                stats["certified image tests"] += 1
    for values in intervals.values():
        assert all(any(u<=x<=v for x in points) for u,v in values)
    stats["multi-label lists"] += 1

for key in sorted(stats):
    print(key,stats[key])
