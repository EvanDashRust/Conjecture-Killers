"""The finite prime cases below the quartic character-sum bound."""
from itertools import combinations
from collections import Counter
from math import isqrt

def certify(pi):
    p=len(pi)
    for x,y in combinations(range(p),2):
        b=(pi[y]-pi[x])%p
        for t in (y-x,p-y+x):
            for s in (b,p-b):
                if (s+t+2)&(s+t+1)==0:
                    return s+t+2
    raise AssertionError((p,pi))

total=Counter()
for p in range(3,127):
    if any(p%d==0 for d in range(2,1+isqrt(p))):continue
    inv=[0,*[pow(x,-1,p) for x in range(1,p)]]
    for a in range(1,p):
        pi=[a*z%p for z in inv]
        total['reciprocal',certify(pi)]+=1
        if p==3:continue  # degree-3 functions reduce to degree ≤2 here
        for c in range(p):
            pi=[(a*x*x*x+c*x)%p for x in range(p)]
            if len(set(pi))==p:
                total['cubic',certify(pi)]+=1
print(dict(sorted(total.items())))
