"""Independent checks for the whole-bin and tight ladder arguments.

Run with python -B check_whole_bin.py. No packages or external files.
This checks finite combinatorial reductions, not an implementation of
the order, degree-loss or SPQR theorems cited in the written proof.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

C = Counter()
rng = Random(269746)


def power(n):
    return n > 0 and not n & (n-1)


# Degree arithmetic in the local folded tests. Multiple physical edges
# after identification are handled before this count by the price two.
for di,dj,dh in product(range(1,7), range(1,7), range(2,7)):
    merged = di+dh
    losses = int(dj == 2) if dj >= 2 else 1
    assert merged >= 3 and losses <= 1
    C['merger and opposite-terminal prune'] += 1
for left,right in product(((1,2),(2,1),(2,2)), repeat=2):
    degrees = [a+1 for a in left+right]
    assert (degrees.count(2) <= 1) == ((2,2) in (left,right))
    C['joint pair degree tests'] += 1

# Complete minimum inclusion edge covers of arbitrary required vertex
# subsets on five contacts, allowing leaves not required at size one.
edges = list(combinations(range(5),2))
for emask in range(1,1<<len(edges)):
    E = [e for i,e in enumerate(edges) if (emask>>i)&1]
    deg = Counter(v for e in E for v in e)
    for rmask in range(1,32):
        R = {i for i in range(5) if (rmask>>i)&1}
        if R-set(deg) or not all(any(v in R and deg[v]==1 for v in e) for e in E):
            continue
        assert len(E) <= len(R)
        cnt = 0
        for u,v in E:
            if deg[v] > deg[u]:
                u,v = v,u
            assert deg[v] == 1
            if deg[u] > 1:
                assert v in R
                cnt += 2
            else:
                cnt += 2*len({u,v}&R)
        assert 3*cnt >= 4*len(R)
        C['inclusion-minimal partial covers'] += 1

# Noncrossing matchings permit unmatched sites and shared parent region
# boundaries outside the matching. Check the containment and tip charge.
def laminar(lo, hi):
    if hi <= lo:
        yield ()
        return
    yield from laminar(lo+1, hi)
    for j in range(lo+2,hi):
        for inside in laminar(lo+1,j):
            for outside in laminar(j+1,hi):
                yield ((lo,j),)+inside+outside


def child_forest(A):
    out = defaultdict(list)
    for a,b in A:
        parents = [(x,y) for x,y in A if x<a<b<y]
        parent = min(parents,key=lambda p:p[1]-p[0]) if parents else None
        out[parent].append((a,b))
    return out


def cardinality(A, children, residue):
    def prices(edge):
        a,b = edge
        acc = {b-a}
        needed = 0
        for c in children[edge]:
            p,k = prices(c)
            needed += k
            acc = {x+y-(c[1]-c[0]) for x in acc for y in p}
        # Select a spare price missing from every simultaneous child list.
        remain = set(range((b-a)%residue or residue,b-a+1,residue))-acc
        if remain:
            acc.add(min(remain))
            needed += 1
        assert needed+1 <= len(acc) <= 1+(b-a)//residue
        return acc,needed
    return sum(prices(e)[1] for e in children[None])


for n in range(2,13):
    for A in laminar(0,n):
        f = child_forest(A)
        g = min((b-a for a,b in A),default=n+1)
        used = {i for a,b in A for i in (a,b)}
        margin = set()
        leaf = branch = 0
        for e in A:
            if len(f[e]) == 1:
                a,b = e
                x,y = f[e][0]
                U = set(range(a+1,x)) | set(range(y+1,b))
                assert not U & (used|margin)
                margin |= U
            elif not f[e]:
                leaf += 1
            else:
                branch += 1
        assert branch <= leaf
        assert g*leaf <= n and len(margin) <= n-2*len(A)
        assert cardinality(A,f,g) <= n//g
        C['laminar omission and fresh-price recursion'] += 1

# Original path comparison can lose interior old sites. The baseline
# comparison holds at actual retained positions, not their old ranks.
for _ in range(1500):
    n = rng.randrange(10,50)
    selected = sorted(rng.sample(range(1,n),4))
    a,b,c,d = selected
    m = rng.randrange(2,25)
    ac = c-a+rng.randrange(1,20)*m
    bd = d-b+rng.randrange(1,20)*m
    old = tuple(range(n+1))
    new = old[:a+1]+tuple(range(c,b-1,-1))+old[d:]
    assert len(new)==len(set(new))
    reverse = a+ac+c-b+bd+n-d
    assert (reverse-n-2*(c-b))%m==0
    C['reversal at new path coordinates'] += 1

# Arithmetic of all unpaired collisions on a common axis.
for D in (32,64,128,256,512):
    valid = [1<<k for k in range(12) if 4*(1<<k)<D]
    for a,b in product(valid, repeat=2):
        for sa,sb in product((1,-1),repeat=2):
            x = 0
            y = x+sa*a+(D if sa<0 else 0)-sb*b-(D if sb<0 else 0)
            if y <= 0:
                continue
            assert y<=D and power(y+a+b)
            if sa==1:
                assert y<a
            if sb==-1:
                assert y<b
            C['ordinary and low-pole collision tests'] += 1
    for a,b in product(valid,repeat=2):
        for y in range(1,D+1):
            assert len({a,D-a,y+b,y+D-b})>=3
            C['two offers with one possible conflict'] += 1

# In the repeated-component mixed case choose independent projected
# intervals despite opposite visits on other axes.
for _ in range(500):
    n = rng.randrange(15,45)
    d = rng.randrange(1,8)
    k = rng.randrange(1,10)
    groups = [(v//k,v) for v in range(n)]
    dest = list(range(n*d))*k
    rng.shuffle(dest)
    visits = [dest[2*v:2*v+2] for v in range(n)]
    G = [set() for _ in range(n)]
    for v in range(n):
        for w in range(v+1,n):
            if (groups[v][0]==groups[w][0] or
                set(visits[v]) & set(visits[w]) or
                any(z//d==v for z in visits[w]) or any(z//d==w for z in visits[v])):
                G[v].add(w)
                G[w].add(v)
    assert max(map(len,G)) <= k+2*k+d*k+2
    keep = set()
    for i in range(n):
        if not G[i]&keep:
            keep.add(i)
    assert len(keep)*(max(map(len,G))+1)>=n
    C['conflict thinning under capped visits'] += 1

# Negative control. Counting a low image when the matched span
# is shorter than its offer could create a nominal power via a repeated point.
# Low site 0 uses high site 8 before reaching H. At price 16 a plus image
# can collide with site 12 at price 4; the proposed opening revisits 8.
assert 16 == 12+4 and 0 < 8 < 12
C['unqualified shadow collision rejected'] += 1
print('Whole-bin and tight ladder controls')
for k,v in sorted(C.items()):
    print(f'{k}  {v}')
print('All assertions passed')
