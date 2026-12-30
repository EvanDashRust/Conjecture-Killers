"""Finite reflection, translated hull, and charge checks; synthetic prices."""
from itertools import combinations
from collections import Counter
from random import Random

rng=Random(39155)
stats=Counter()
def adj(A):
    return {x for x in A if x+1 in A}

for size in range(1,13):
    for mask in range(1,1<<size):
        A={i for i in range(size) if mask>>i&1}
        J=adj(A)
        assert 2*len(A)<=size+len(J)+1
        left=set()
        for x in sorted(J):
            if x-1 not in left:
                left.add(x)
        assert 2*len(left)>=len(J)
        stats['adjacency and matching']+=1

# Use a common scale and make synthetic disjoint reflected choices.
# These tests enforce only the D hit exclusion used in the center count.
for D in (64,128,256,512):
    for _ in range(120):
        u=rng.randrange(100)
        origins=sorted(rng.sample(range(u,u+D//32),rng.randrange(1,D//32+1)))
        ambient={t for t in range(u,u+3*D+1) if rng.randrange(7)<3}
        ambient.update(range(u+D//2,u+D//2+2))
        Z=len(adj(ambient))
        menus={}
        for x in origins:
            b=rng.randrange(D,2*D)
            allowed={t for t in ambient if x<t<=x+b}
            for y,T in menus.items():
                allowed.difference_update(2*y+D-v for v in T)
            menus[x]=allowed
        centers=[x+D//2 for x in origins[:-1]]
        last=origins[-1]
        for x,c in zip(origins,centers):
            J=range(c-D//8,c+D//8+1)
            covered=len(ambient.intersection(J))
            deficit=max(0,len(J)//2-covered)
            wrong=sum((c-h in ambient)==(c+h in ambient) for h in range(1,D//8+1))
            holes=sum(len((ambient.intersection(J))-menus[y]) for y in (x,last))
            assert not any(2*c-v in menus[last] for v in menus[x])
            assert wrong <= 2*holes+deficit+1
            stats['reflection pairs']+=len(J)//2
        for a,b,c in combinations(centers,3):
            triple=[a+b-c,b+c-a,c+a-b]
            assert len(set(triple))==3
            assert any((r in ambient)==(s in ambient) and
                       (r+s)//2 in (a,b,c) and 0<abs(r-s)<=D//4
                       for r,s in combinations(triple,2))
            stats['center triples']+=1
        for t in adj(ambient):
            assert sum(j<=t<=j+3*D for j in range(0,u+4*D,D//32))<=97
            stats['window charges']+=1
for key,num in sorted(stats.items()):
    print(key,num)
