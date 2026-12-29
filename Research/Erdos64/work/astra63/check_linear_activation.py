"""Finite checks of activation, route change and mixed-node arithmetic."""
from itertools import combinations
from fractions import Fraction
from random import Random
from collections import Counter
rng=Random(641231)
counts=Counter()

def paths(adj):
    def extend(route):
        if route[-1]==1:
            yield tuple(route)
        else:
            for u in adj[route[-1]]:
                if u not in route:
                    yield from extend(route+[u])
    return list(extend([0]))

def weight(path,ws):
    return sum(ws[tuple(sorted(e))] for e in zip(path,path[1:]))

def changes(old,target,weights):
    while old!=target:
        i=0
        while old[i+1]==target[i+1]: i+=1
        j=next(j for j in range(i+1,len(target)) if target[j] in old[i+1:])
        k=old.index(target[j])
        cyc=target[i:j+1]+old[k-1:i-1:-1] if i else target[:j+1]+old[k-1::-1]
        assert cyc[0]==cyc[-1] and len(cyc)>=4 and len(set(cyc))==len(cyc)-1
        nxt=target[:j+1]+old[k+1:]
        assert len(nxt)==len(set(nxt))
        assert abs(weight(nxt,weights)-weight(old,weights))<=weight(cyc,weights)
        old=nxt
        counts["elementary flips"]+=1

for n in range(3,7):
    es=list(combinations(range(n),2))
    masks=(range(1<<len(es)) if n<6 else [rng.getrandbits(len(es)) for _ in range(1500)]+[(1<<len(es))-1])
    ws={e:rng.randint(1,500) for e in es}
    for mask in masks:
        adj=[set() for _ in range(n)]
        for i,(u,v) in enumerate(es):
            if mask>>i&1:
                adj[u].add(v);adj[v].add(u)
        pp=paths(adj)
        for old in pp:
            for target in pp:
                changes(old,target,ws)
                counts["route pairs"]+=1

def sumset(sets):
    s={0}
    for a in sets:
        s={x+y for x in s for y in a}
    return s

def maxgap(a):
    t=sorted(a)
    return max((y-x for x,y in zip(t,t[1:])),default=0)
for case in range(1000):
    sets=[{rng.randrange(1,90) for _ in range(rng.randrange(1,12))} for i in range(rng.randrange(1,8))]
    m=sumset(sets)
    width=max(map(maxgap,sets))
    assert maxgap(m)<=width
    assert {r+a for r in range(width+1) for a in m}==set(range(min(m),max(m)+width+1))
    counts["product menus"]+=1

for q in [1,2,3]:
    for defect in range(3,100):
        # Charged notation, m=actual units minus number of terms.
        for k in range(1,100):
            m=defect+(q-1)*k  # deficit m-(q-1)*k
            for gap in range(1,(defect+1)//2):
                D=2**16
                S=D+gap
                low=S-m
                if low<2*k: continue
                assert S>D and 2*S-defect<2*D
                assert S<=D+Fraction(m,2)
                counts["activated integer bands"]+=1
    for r in range(-10,101):
        # External price extrema d',p' relative to r=D-l.
        for dp in range(1,210):
            if dp<r+1:continue
            upper=2*r-q-1
            assert upper<=2*dp-q-3
            if q>=2: assert upper<2*dp-4
            if upper>=2*dp-4: assert q==1 and dp==r+1
            counts["one-piece comparisons"]+=1

for exponent in range(10,40):
    D=2**exponent
    for M in [3, D//512, D//257]:
        for gamma in [Fraction(1,1),Fraction(3,4),Fraction(1,1000)]:
            X=M/gamma
            if D<=256*X:continue
            K=Fraction(D+M,2)
            assert 2*X<=D/2-2*M
            assert 3*(D/2-2*M)>D+M/2
            assert D-3*M/2-X>K
            assert D/4-23*M>4*M
            assert 28*X<D/4
            assert 6*M+14*M+14*X+K/2<D/2-5*M/2
            counts["half-scale ledgers"]+=1

for k,v in sorted(counts.items()):print(k,v)
