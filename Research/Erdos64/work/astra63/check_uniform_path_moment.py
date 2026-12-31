"""Boundary and interpolation controls. No estimate on a candidate graph."""
from collections import Counter
from math import sqrt, log
from random import Random
rng = Random(413039)
cnt = Counter()
for _ in range(5000):
    sizes = [rng.randint(3, 10**6) for x in range(rng.randint(1,32))]
    wsum = sum(sizes)
    n, h = wsum+rng.randint(0,10**6), len(sizes)
    left = sum(sqrt(w*log(2+w)) for w in sizes)
    right = sqrt(n*h*log(2+n/h))
    assert left <= right*(1+1e-11)
    alpha = rng.random()
    assert sum(w**(1-alpha) for w in sizes) <= h**alpha*wsum**(1-alpha)*(1+1e-11)
    cnt["jensen"] += 1

    n = rng.randint(2, 450)
    threshold = rng.randint(2,n)
    bad = {v for v in range(n) if rng.random()<.15}
    segs = 0
    single = 0
    pp = 0
    i = 0
    while i+threshold <= n:
        p = rng.randint(threshold, n-i)
        pp += 1
        t = 0
        for v in range(i,i+p):
            if v not in bad:
                if not t:
                    segs += 1
                t += 1
            else:
                single += (t==1)
                t = 0
        single += (t==1)
        i += p
    assert single <= segs <= pp+len(bad)
    cnt["splits"] += 1
    cnt["segments"] += segs

for k,v in sorted(cnt.items()):
    print(k,v)
