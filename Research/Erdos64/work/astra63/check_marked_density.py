"""Finite regressions for the marked density and short link proofs."""
from collections import Counter
from itertools import combinations,product
from math import gcd
from random import Random
import networkx as nx

stats=Counter()
for d in (2,4,8,16,32):
    order=[x for i in range(d) for x in (i,i+d)]
    pairs=list(zip(order,order[1:]+order[:1]))
    assert len(set(x for x,y in pairs))==len(set(y for x,y in pairs))==2*d
    for a,b in product(range(d),repeat=2):
        assert not sum(a if x<y else b for x,y in pairs)%d
        stats["directed residue pairs"]+=1

for mask in range(1,1<<20):
    steps=[2*d for d in range(1,21) if mask>>(d-1)&1]
    g=gcd(*steps)
    if g&(g-1):continue
    h=steps[0]
    occupied=1
    for p in steps:
        shift=p%h
        for _ in range(h):
            alt=occupied|(((occupied<<shift)|(occupied>>(h-shift)))&((1<<h)-1))
            if occupied==alt:break
            occupied=alt
    assert occupied==((1<<h)-1)//((1<<g)-1)
    assert g in (2,4,8,16,32)
    stats["gcd palettes at powers of two"]+=1


def walks(N,Y,n):
    for x in Y:
        S=[(x,)]
        while S:
            P=S.pop()
            for z in N[P[-1]]:
                if z in P:continue
                if z in Y:
                    if len(P)==n and x<z:yield P+(z,)
                elif len(P)<n:
                    S.append(P+(z,))


for G in nx.graph_atlas_g():
    if len(G)<3:continue
    N={i:set(G[i]) for i in G}
    if any(len(N[x]&N[y])>=2 for x,y in combinations(G,2)):continue
    # At most seven vertices, no square, hence dyadic-free.
    for mask in range(1<<len(G)):
        Y={i for i in G if mask>>i&1}
        T=set()
        for d in (2,4):
            used=set()
            for P in walks(N,Y,d):
                U=set(P[1:-1])
                if not U&used:used|=U
            T|=used
        F=set(G)-T-Y
        A={v for v in F if N[v]&Y}
        assert all(len(N[v]&Y)==1 for v in A)
        assert all(len(N[v]&A)<2 for v in F)
        e=sum(len(N[v]&F) for v in F)//2
        inside=sum(len(N[v]&(T|Y)) for v in T|Y)//2
        assert e+len(A)+inside+sum(len(N[v]&F) for v in T)==G.number_of_edges()
        stats["marked transfers"]+=1

rng=Random(6415802)
for _ in range(10000):
    a=[rng.randrange(2049) for _ in range(32)]
    dyadic_sum=sum((1<<j)*sum(d>(1<<j) for d in a) for j in range(2,14))
    assert dyadic_sum<=2*sum(a)
    stats["degree tail tests"]+=1
print("Finite checks passed. No asymptotic threshold evaluated.")
for k,v in sorted(stats.items()):print(k,v)
