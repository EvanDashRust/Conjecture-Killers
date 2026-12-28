"""Finite control for independent triplet transversals.
The printed rim is not assumed to be longest. No search input is needed.
"""
from collections import Counter
from itertools import product
def run():
    w='012340563175421604736257'
    n=len(w)
    classes=[[i for i,c in enumerate(w) if int(c)==x] for x in range(8)]
    assert n==24 and all(len(p)==3 for p in classes)
    g=[set() for _ in range(n+8)]
    for i,c in enumerate(w):
        for j in ((i+1)%n,n+int(c)):
            g[i].add(j);g[j].add(i)
    assert all(len(a)==3 for a in g)
    def has(k):
        def go(q):
            if len(q)==k:return q if q[0] in g[q[-1]] else None
            for x in sorted(g[q[-1]]):
                if x>q[0] and x not in q:
                    a=go(q+[x])
                    if a:return a
        for i in range(len(g)):
            a=go([i])
            if a:return a
    assert not has(4) and not has(8)
    assert has(16)
    print('Control graph: no C4/C8, a C16 is',has(16))
    counts=Counter()
    C=[(1<<((i-1)%n))^(1<<i)^(1<<((i+1)%n))^sum(1<<j for j in classes[int(c)]) for i,c in enumerate(w)]
    for U in product(*classes):
        if any((i+1)%n in U for i in U):continue
        s={0}
        for v in U:s|={C[v]^t for t in s}
        d=8-(len(s).bit_length()-1)
        count=0
        for mask in range(256):
            centers=[u for x,u in enumerate(U) if mask>>x&1]
            hits={(v+i)%n for v in centers for i in (-1,0,1)}
            if len(hits)==3*len(centers) and all(mask>>int(w[y])&1 for y in hits):count+=1
        assert count==1<<d
        counts[d]+=1
    print('Independent transversals by nullity',sorted(counts.items()))
    assert counts=={1:82,2:1}
if __name__=='__main__':
    assert __debug__
    run()
