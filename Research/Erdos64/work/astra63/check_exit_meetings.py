"""Enumerate coalescing ascent patterns for two groups of two leaves with two exits each."""
from functools import lru_cache
from itertools import combinations

def allowed(i,j,h):
    d=0 if i//2==j//2 else 2 if i//4==j//4 else 4
    return (d or h) and d+2+2*h not in (4,8,16)

@lru_cache(None)
def count(mask,h):
    if h==0:
        return int(all(allowed(i,j,0) for i,j in combinations(range(8),2) if mask>>i&1 and mask>>j&1))
    return split(mask,h)

@lru_cache(None)
def split(mask,h):
    if not mask:
        return 1
    s=mask
    ans=0
    while s:
        t=mask^s
        if s&(mask&-mask) and all(allowed(i,j,h) for i in range(8) if s>>i&1 for j in range(8) if t>>j&1):
            ans+=count(s,h-1)*split(t,h)
        s=(s-1)&mask
    return ans

for h in range(5):
    n=count(255,h)
    print("common by height",h,"patterns",n)
    assert (n>0)==(h>=3)
