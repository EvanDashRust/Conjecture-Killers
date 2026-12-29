"""Finite controls for the crossing bound. No compactness test is claimed."""
from itertools import combinations

def possible(n,g):
    # Coordinates 0..n, ear cost zero. Every coordinate must be covered.
    edges=[(x,y) for x in range(n+1) for y in range(x+g,n+1)]
    incident=[0]*(n+1)
    blocked=[1<<i for i in range(len(edges))]
    for i,(x,y) in enumerate(edges):
        incident[x] |= 1<<i
        incident[y] |= 1<<i
        for j,(z,w) in enumerate(edges[:i]):
            if z<x<w<y and x-z+y-w<g:
                blocked[i] |= 1<<j
                blocked[j] |= 1<<i
    def search(avail,need):
        if not need:
            return True
        choices=min((avail&incident[i] for i in range(n+1) if need>>i&1),
                    key=int.bit_count)
        while choices:
            v=choices&-choices
            choices ^= v
            idx=v.bit_length()-1
            x,y=edges[idx]
            if search(avail&~blocked[idx],need&~((1<<x)|(1<<y))):
                return True
            avail ^= v
        return False
    return search((1<<len(edges))-1,(1<<(n+1))-1)

for n in range(5,26):
    best=next(g for g in range(n//2+1,0,-1) if possible(n,g))
    assert best==n//3+1,(n,best)
print("grid span thresholds n=5..25 verified as floor(n/3)+1")

tests=0
for n in range(3,19):
    for a,b,c,d in combinations(range(n+1),4):
        for h in range(1,5):
            for k in range(1,5):
                route=(list(range(a+1))+list(range(n+1,n+h))+
                       list(range(c,b-1,-1))+list(range(n+h,n+h+k-1))+
                       list(range(d,n+1)))
                assert len(set(route))==len(route)
                assert n+1-len(route)==(b-a)+(d-c)-h-k
                tests+=1
print("crossing surgeries =",tests)

for k in range(1,301):
    family=[(0,t) for t in range(k,2*k+1)]+[(x,3*k-x) for x in range(k+1)]
    assert {z for edge in family for z in edge}==set(range(3*k+1))
    assert min(y-x for x,y in family)>=k
    for (a,b),(c,d) in combinations(family,2):
        assert not a<c<b<d or c-a+d-b>=k
print("B=3 limiting example verified on 300 grids")
