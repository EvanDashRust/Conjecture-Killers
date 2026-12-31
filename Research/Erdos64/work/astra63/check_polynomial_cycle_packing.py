"""Finite controls for the fixed charge and private-piece sampling.

Python 3 standard library. Long private arcs are compressed to edges with
integer lengths. No test of the separate circumference theorem occurs here.
"""
from collections import Counter
from itertools import permutations, combinations, product
from fractions import Fraction as F
from random import Random

C = Counter()
R = Random(512710)
M, w = 1024, 4
c = M // 4


def cycles_of(perm):
    left = set(range(len(perm)))
    cycles = []
    while left:
        i = min(left)
        a = []
        while i in left:
            left.remove(i)
            a.append(i)
            i = perm[i]
        assert i == a[0]
        cycles.append(a)
    return cycles


def audit_ring(r, perm, hosts, large, small, gaps, orientations):
    # Cut bin j on its large cycle between (j,0) and (j,1). Its
    # outer segment connects (j,1) to (perm[j],0). The bipartite
    # circuit has small i between large bins i-1 and i.
    adj = {}
    def add(u, v, cost, kind):
        assert u != v and cost > 0
        adj.setdefault(u, []).append((v,cost,kind))
        adj.setdefault(v, []).append((u,cost,kind))
    for j in range(r):
        add((1,j,1),(1,perm[j],0),large[j],1)
        add((0,j,0),(0,j,1),small[j],2)
        add((0,j,1),(1,j,orientations[j]),1,0)
        add((0,(j+1)%r,0),(1,j,1-orientations[j]),1,0)
    assert all(len(e)==2 for e in adj.values())
    seen, lengths = set(), []
    for x in adj:
        if x in seen:
            continue
        prev, u = None, x
        kinds = []
        length = 0
        while u not in seen:
            seen.add(u)
            v,price,kind = next(t for t in adj[u] if t[0]!=prev)
            length += price
            kinds.append(kind)
            prev,u = u,v
        assert u==x and 1 in kinds and 2 in kinds
        assert length >= M
        lengths.append(length)
    assert 1 <= len(lengths) <= r
    old = sum(small)+sum(large)+sum(gaps)
    new = sum(lengths)
    assert new - c*len(lengths) > old - c*(r+len(hosts))
    C['short circuits with genuine endpoint pairings'] += 1
    if len(lengths)>1:
        C['surgeries yielding multiple circuits'] += 1
    if len(hosts)==1 and len(lengths)==r and r>1:
        C['one large host split into the maximum number'] += 1


for r in range(1,7):
    for perm in permutations(range(r)):
        hosts = cycles_of(perm)
        gaps = [R.randint(1,w) for _ in range(2*r)]
        small = [M-gaps[i] + R.randint(0,4) for i in range(r)]
        large = [w+R.randrange(3) for _ in range(r)]
        for p in hosts:
            large[p[-1]] += 2*M
        for flags in product((0,1),repeat=r):
            audit_ring(r,perm,hosts,large,small,gaps,flags)

# Partial last bin and cyclic distance in either direction.
for m in range(1,40):
    col = []
    for i in range(m):
        used = {col[j] for j in range(i) if min(i-j,m-i+j)<=2}
        col.append(min(set(range(5))-used))
    for color in set(col):
        marked = [i for i,h in enumerate(col) if h==color]
        if len(marked)<2:
            continue
        for a,b in zip(marked,marked[1:]+marked[:1]):
            mid = [(a+i)%m for i in range(1,(b-a)%m)]
            assert len(mid)>=2 and any(i<m-1 for i in mid)
            C['cyclic separation with partial last bin'] += 1

# Without spacing, each of the split small arcs can be shorter than
# the required threshold. This is a numerical guard against discarding it.
assert (M-w)+1+2 < M
C['unspaced short-segment obstruction'] += 1

# Restore all separator vertices in random tests with split cycles, an
# entirely absorbed cycle, and a high site incident to all private pieces.
for _ in range(500):
    ncycles = R.randint(1,8)
    E, sep, pieces, cycles = set(), {0}, [], []
    nxt=1
    for i in range(ncycles):
        nc = R.randint(6,11)
        vertices = list(range(nxt,nxt+nc))
        nxt += nc
        A = set()
        for x,y in zip(vertices,vertices[1:]+vertices[:1]):
            E.add((x,y))
            if (i==0 and ncycles>1) or R.randrange(4)==0:
                sep.add(x)
            else:
                A.add(x)
        if A:
            for t in range(R.randrange(12)):
                E.add((R.choice(sorted(A)),nxt))
                E.add((nxt,0))
                A.add(nxt)
                nxt+=1
        pieces.append(A)
        cycles.append(set(vertices))
    for A in pieces:
        for v in A:
            E.add((0,v))
    adj = [set() for i in range(nxt)]
    for x,y in E:
        adj[x].add(y)
        adj[y].add(x)
    low = {i for i,e in enumerate(adj) if len(e)<3}
    for q in range(1,ncycles+1):
        ok = False
        for choice in combinations(range(ncycles),q):
            keep = sep.union(*(pieces[i] for i in choice))
            assert all(cycles[i]<=keep for i in choice)
            assert all(adj[v]<=keep for v in keep-sep)
            zp = sum(len(adj[v]&keep)<3 for v in keep)
            pi = F(q,ncycles)
            if len(keep)<=len(sep)+4*pi*nxt and zp<=len(sep)+4*pi*len(low):
                ok = True
            C['samples retaining complete original cycles and stars'] += 1
        assert ok
        C['joint order and deficiency estimate'] += 1

# Round-free asymptotic exponent tests.
for delta in (F(1,2),F(1,10),F(1,50),F(7,8),F(9,10)):
    rho = delta/10
    eps = delta/100
    a = delta
    while a<1:
        b=min(F(1),(1+rho/2)*a)
        assert 1-a+2*(b-a)<1-delta/2
        assert 1-delta/2<(1-rho)*(1-eps)
        assert b*(1-rho)<a
        assert 1-rho-eps<(1-rho)*(1-eps)
        C['descending threshold, deletion and sample exponents'] += 1
        a=b

print('Polynomial cycle-packing controls')
for k,v in sorted(C.items()):
    print(f'{k}  {v}')
print('All assertions passed')
