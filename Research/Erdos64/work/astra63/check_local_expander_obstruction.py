"""Finite local controls. Uses the Python standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
if not __debug__:
    raise RuntimeError("enable assertions")

totals = Counter()
# Subsets of possible edges touching the interior, through five open sites.
for s in range(1, 6):
    pairs = list(combinations(range(s), 2))
    for mask in range(1 << len(pairs)):
        base = [set() for _ in range(s+2)]
        for i, (a, b) in enumerate(pairs):
            if mask >> i & 1:
                base[a].add(b)
                base[b].add(a)
        extra = [[v for v in range(4) if len(base[x])+v.bit_count() >= 3]
                 for x in range(s)]
        for row in product(*extra):
            if not any(v&1 for v in row):
                continue
            adj = [a.copy() for a in base]
            for x,v in enumerate(row):
                for j in range(2):
                    if v>>j&1:
                        adj[x].add(s+j)
                        adj[s+j].add(x)
            left = set(range(s+2))
            while any(len(adj[v])<2 for v in left):
                v = next(v for v in left if len(adj[v])<2)
                left.remove(v)
                for w in adj[v]:
                    adj[w].remove(v)
            assert left and sum(len(adj[v])==2 for v in left)<=2
            totals["pruned configurations"] += 1

for h in range(3,400):
    q = h & -h
    if q == h:
        continue
    period = 1
    while pow(2,period,h//q)!=1:
        period += 1
    assert period <= h
    for k in range(16):
        a = 1<<k
        if 2*a<q:
            continue
        target = pow(2,k+1+period*1000,h)
        assert target == (2*a)%h
        for p in [h, 2*h, h//2 if h%2==0 else 3*h]:
            assert (target-p-2*a-p)%h == 0
            totals["bounded residues"] += 1

for a,b in product([1<<i for i in range(10)], repeat=2):
    C = 4096
    for j in {a-b, b-a, C-a-b, a+b-C}:
        if j<=0:
            continue
        assert len({a,C-a,j+b,j+C-b})==3
        assert j+a+b in (C,2*max(a,b)) and j+a+b>=4
        totals["paired image collisions"] += 1

for h in range(400,4001):
    assert Fraction(3,2)*(1-Fraction(102,h)) >= Fraction(447,400)
    totals["large moduli"] += 1
for k in sorted(totals):
    print(k,totals[k])
print("Finite checks only")
