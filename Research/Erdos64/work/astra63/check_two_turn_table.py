"""Tests with formal scores and with true cubic quotient cycles.
No physical structures assumed in the valuation tests.
"""
from check_dyadic_slack_rank import rank, cycle_masks, union_list, val, power
from collections import Counter
from itertools import combinations, product
from random import Random

rng = Random(7538)
stats = Counter()


def u(d):
    assert d >= 0
    p = 1
    for _ in range(d):
        p ^= p<<1
    return p


for r in range(4,101):
    a = [[u(r-4) << (int(i>0)+int(j>0)) for i in range(4)] for j in range(4)]
    for i0,j0 in product(range(4),repeat=2):
        res = 0
        for i,j in product(range(4),repeat=2):
            res ^= a[i][j] << (int(i==i0>0)+int(j==j0>0))
        assert res == u(r-2+int(i0>0)+int(j0>0))
        stats['formal shifts'] += 1
    for i in range(1,4):
        assert a[i][0]&2
        assert a[i][1].bit_length() == r-1


def examine(n, E, bipartite=False):
    r = rank(n,E,(1<<len(E))-1)
    assert r==n//2+1 and r>=4
    C = cycle_masks(n,E)
    V = {c:{x for i,e in enumerate(E) if (c>>i)&1 for x in e} for c in C}
    F = union_list(C)
    assert len(F)==1<<r
    nei = [sorted(w for e in E if v in e for w in e if w!=v) for v in range(n)]
    assert all(len(a)==3 for a in nei)
    for x,y in combinations(range(n),2):
        def turns(v):
            L = sorted(i for i,e in enumerate(E) if v in e)
            return [0] + [(1<<i)|(1<<j) for i,j in combinations(L,2)]
        X,Y=turns(x),turns(y)
        top=set()
        weights=[rng.randrange(1,5) for e in E]
        scores={c:sum(w for i,w in enumerate(weights) if c>>i&1)+int(x in V[c])+int(y in V[c])-power(len(V[c])) for c in C}
        # Increase every edge charge uniformly if needed.
        for c in C:
            scores[c]+=2*len(V[c])
        table=[[0]*4 for _ in range(4)]
        for mask,fam in F:
            i=X.index(mask & (X[1]|X[2]))
            j=Y.index(mask & (Y[1]|Y[2]))
            a=sum(scores[c] for c in fam)
            table[i][j]^=1<<a
            deficit=n-mask.bit_count()+sum(2-len(V[c])%2 for c in fam)
            if deficit<=2:
                if bipartite:
                    assert len(fam)==1 and mask.bit_count()==n
                top.add((i,j))
        for i0,j0 in product(range(4),repeat=2):
            res = 0
            for i,j in product(range(4),repeat=2):
                res ^= table[i][j] << (int(i==i0>0)+int(j==j0>0))
            assert val(res)>=r-2+int(i0>0)+int(j0>0)
            stats['quotient valuations'] += 1
        full = set(product(range(1,4),repeat=2)) <= top
        common=set(nei[x])&set(nei[y])
        if n==6 or len(common)>=2 or (bipartite and common) or y in nei[x]:
            assert not full
        stats['all nine present' if full else 'failed near-spanning test'] += 1


prism = [(0,2),(0,3),(0,4),(1,3),(1,4),(1,5),(2,4),(2,5),(3,5)]
examine(6,prism)
examine(6,list(product(range(3),range(3,6))),True)
for k in range(4,9):
    n = 2*k
    E = [(i,(i+1)%k) for i in range(k)] + [(k+i,k+(i+1)%k) for i in range(k)] + [(i,k+i) for i in range(k)]
    examine(n,E,k%2==0)
    mob = [(i,(i+1)%n) for i in range(n)]+[(i,i+k) for i in range(k)]
    examine(n,mob,k%2==1)
# Two copies of K3,3 minus an edge joined by a two-edge cut.
base = list(product(range(3),range(3,6)))[1:]
examine(12, base+[(a+6,b+6) for a,b in base]+[(0,9),(3,6)],True)
for k in sorted(stats):
    print(k,stats[k])
