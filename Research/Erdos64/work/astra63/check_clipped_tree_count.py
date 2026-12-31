"""Finite structural checks for clipped_tree_count.md, signed_star_count.md.
No formal verification or asymptotic estimates.
"""
from collections import Counter
from itertools import combinations,product
from math import gcd
from random import Random

rng=Random(6412001)
stats=Counter()


def cover(n,pairs):
    """Index pairs selected by the three-colour sweep."""
    edges=set(pairs)
    spans=[[],[],[]]
    endpoints=[[],[]]
    first=0
    while first<n:
        left=min((a for a,b in edges if a>=first),default=n)
        endpoints[0].extend(range(first,left))
        if left==n:break
        j=0
        endpoints[0].append(left)
        while True:
            candidates=[(b,a) for a,b in edges if a<=left<b]
            if not candidates:break
            b,a=max(candidates)
            spans[j%3].append((a,b))
            j+=1
            left=b
            endpoints[j%2].append(left)
        first=left+1
    used=set()
    for L in endpoints:
        assert all((a,b) not in edges for a,b in combinations(L,2))
        used.update(L)
    for S in spans:
        for a,b in S:
            assert (a,b) in edges
            used.update(range(a+1,b))
        for (a,b),(c,d) in combinations(S,2):
            assert b<c and all((x,y) not in edges for x in (a,b) for y in (c,d))
    assert used==set(range(n))
    stats['conflict graphs']+=1


def trees():
    # A tree on a spine with a distinct private stalk to each leaf.
    for _ in range(30000):
        t=sorted(rng.sample(range(100),4))
        a,b,c,d=t
        slots=[rng.randrange(20) for _ in range(4)]
        lengths=[rng.randint(1,100) for _ in range(4)]
        def s(i,j):
            return t[j]-t[i]-lengths[i]-lengths[j]-abs(slots[i]-slots[j])
        if max(min(slots[:2]),min(slots[2:]))>min(max(slots[:2]),max(slots[2:])):continue
        assert s(0,3)+s(1,2)-s(0,1)-s(2,3)>=2*(c-b)
        delta=max(abs(s(i,j)) for i,j in combinations(range(4),2))
        assert 2*delta>=c-b
        stats['tree intersections']+=1


def stars():
    for _ in range(10000):
        t=sorted(rng.sample(range(80),7))
        p=[rng.randint(1,10) for _ in t]
        if any(len({x+q*b for x,b in zip(t,p)})<7 for q in (-1,1)):continue
        def s(i,j):return t[j]-t[i]-p[i]-p[j]
        vals=[s(i,j) for i,j in combinations(range(7),2)]
        g=gcd(*vals)
        assert g>0
        assert all((2*p[i])%g==0 for i in range(1,6))
        assert all((t[j]-t[i])%(g//gcd(g,2))==0 for i,j in combinations(range(1,6),2))
        assert any(all(s(i,j)!=0 for i,j in combinations(T,2)) for T in combinations(range(1,6),3))
        stats['seven-leaf stars']+=1


if __name__=='__main__':
    for n in range(1,7):
        edges=list(combinations(range(n),2))
        for mask in range(1<<len(edges)):
            cover(n,[e for i,e in enumerate(edges) if mask>>i&1])
    for n in (10,40,100):
        for _ in range(100):
            cover(n,[e for e in combinations(range(n),2) if rng.random()<.1])
    trees()
    stars()
    for label in sorted(stats):
        print(label,stats[label])
