"""Topology of activated rank tests in exact_bad_matching and exact_flexible_rungs.

Run python -B check_exact_spines.py with Python 3. Replacing each true rung
by a separate edge tests only the incidence geometry. Prices are verified
against the independently counted edges with the rung costs restored.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product

C = Counter()
pairs = list(combinations((3, 4, 5), 2))


def site(axis, i):
    return axis, i


def geometry(signs, order, gaps, jumps, expect=None):
    n = 60
    E = {frozenset(((a, i), (a, i+1))) for a in order for i in range(n)}
    for a, i, j in gaps:
        assert i != j
        u, v = sorted((i, j))
        for h in range(u, v):
            E.remove(frozenset(((a, h), (a, h+1))))
    cost = len(E)
    for a, i, b, j, d in jumps:
        assert d > 0
        v = frozenset(((a, i), (b, j)))
        assert len(v) == 2 and v not in E
        E.add(v)
        cost += d
    adj = {}
    for uv in E:
        u, v = uv
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    ends = [(a, i) for a in order for i in (0, n)]
    assert {x for x in adj if len(adj[x]) == 1} == set(ends)
    assert all(1 <= len(e) <= 2 for e in adj.values())
    seen, matching = set(), {}
    for x in ends:
        if x in seen:
            continue
        u, v = None, x
        while v not in seen:
            seen.add(v)
            t = [w for w in adj[v] if w != u]
            if not t:
                break
            assert len(t) == 1
            u, v = v, t[0]
        assert v in ends and v != x
        matching[x], matching[v] = v, x
    assert seen == set(adj)
    for i, a in enumerate(order):
        b = order[(i+1) % len(order)]
        v, w = (a, n if signs[a] else 0), (b, 0 if signs[b] else n)
        adj[v].append(w)
        adj[w].append(v)
    assert all(len(x) == 2 for x in adj.values())
    parts = {}
    for x in sorted(adj):
        if x in parts:
            continue
        u, v = None, x
        while v not in parts:
            parts[v] = x
            a, b = adj[v]
            u, v = v, (a if b == u else b)
        assert v == x
    count = len(set(parts.values()))
    if expect is not None:
        assert count == expect
    return cost, matching, parts


def base(a, j):
    return 5*j + 2


def free_check(signs, order, gaps, jumps, free, intact):
    before, match, real = geometry(signs, order, gaps, jumps, 1)
    assert all(site(free, i) not in real for i in range(16, 29))
    assert all(site(intact, i) in real for i in range(16, 29))
    for orient in (1, -1):
        x = {i: base(intact, i) for i in (3,4,5)}
        y = {i: base(free, 4+orient*(i-4)) for i in (3,4,5)}
        p = {3: 9, 4: 4, 5: 12}
        G = {}
        for i,j in pairs:
            low, high = sorted((y[i], y[j]))
            # Restore only the newly used part of the old free interval.
            g = []
            for a,u,v in gaps:
                u,v = sorted((u,v))
                if a == free and u < low and high < v:
                    g.extend([(a,u,low),(a,high,v)])
                else:
                    g.append((a,u,v))
            g.append((intact,x[i],x[j]))
            h = jumps+[(intact, x[k], free, y[k], p[k]) for k in (i,j)]
            after, match2, _ = geometry(signs, order, g, h, 1)
            assert match2 == match
            G[i,j] = before-after
            assert G[i,j] == abs(x[j]-x[i])-abs(y[j]-y[i])-p[i]-p[j]
            C['actual endpoint pairing after a detour'] += 1
            for side in (intact, free):
                xx, yy = x.copy(), y.copy()
                (xx if side == intact else yy)[i] += 1
                lo, hi = sorted((yy[i], yy[j]))
                g2 = []
                for a,u,v in gaps:
                    u,v = sorted((u,v))
                    if a == free and u < lo and hi < v:
                        g2.extend([(a,u,lo),(a,hi,v)])
                    else:
                        g2.append((a,u,v))
                g2.append((intact,xx[i],xx[j]))
                h2 = jumps+[(intact,xx[k],free,yy[k],11) for k in (i,j)]
                h1 = jumps+[(intact,x[k],free,y[k],11) for k in (i,j)]
                s, _, _ = geometry(signs, order, g, h1, 1)
                s2, m2, _ = geometry(signs, order, g2, h2, 1)
                assert abs(s2-s) == 1 and m2 == match
                C['flexible move on freed or intact side'] += 1
        assert G[3,4]+G[4,5]-G[3,5] == -2*p[4]
        C['signed middle-price identity'] += 1


# Single return, an intact tail on the same affected bin, and the reversed
# two-switch pairing restoration used to obtain a monotone sublist.
for sx, sy in product(range(2),repeat=2):
    signs = sx, sy
    free_check(signs,[0,1],[(0,8,40)],[(0,8,0,40,3)],0,1)
    for inv in (0,1):
        b1, b2 = ((4,9) if inv == 0 else (37,48))
        if sx != sy:
            b1,b2 = b2,b1
        free_check(signs,[0,1],[(0,8,40),(1,b1,b2)],
                   [(0,8,1,b1,4),(0,40,1,b2,7)],0,1)
    ptr = None
    jmp, cut = [], []
    for i,j,k,l in ((9,12,32,39),(25,37,10,17)):
        if sx != sy:
            k,l = 60-k,60-l
        h = [(0,i,1,k,3),(0,j,1,l,5)]
        g = [(0,i,j),(1,k,l)]
        _, m1, _ = geometry(signs,[0,1],g,h,1)
        if ptr is not None:
            assert ptr == m1
        ptr = m1
        jmp.extend(h)
        cut.extend(g)
    assert geometry(signs,[0,1],cut,jmp,1)[1] == geometry(signs,[0,1],[],[],1)[1]
    C['double switch restores old pairing'] += 1

    # Query from high rank on 0 to low on 1; second path just above low.
    # Every untouched middle rank enters an intact 1 tail.
    for high in (0,1):
        gaps = [(0,11,41),(1,6,11)]
        jumps = [(0,41,1,6,5),(0,11,1,11,6)]
        count = 1 if sx != sy else 2
        geometry(signs,[0,1],gaps,jumps,count)
        if count == 2:
            a,b = ((48,53) if high else (2,4))
            gaps.extend([(0,a,b),(1,a,b)])
            jumps.extend([(0,a,1,a,3),(0,b,1,b,4)])
        free_check(signs,[0,1],gaps,jumps,0,1)
        C['opposite-bin query and optional guards'] += 1

# Third-bin query. Locate the exterior tail not containing the untouched bin.
for signs in product(range(2),repeat=3):
    for order in ([0,1,2],[0,2,1]):
        for c,d in ((10,40),(40,10)):
            gaps = [(0,12,42),(2,c,d)]
            jumps = [(0,12,2,c,2),(0,42,2,d,6)]
            _, _, parts = geometry(signs,order,gaps,jumps)
            if len(set(parts.values())) == 2:
                a,b = ((3,7) if parts[0,5] != parts[1,5] else (48,54))
                assert parts[0,a] != parts[1,a]
                gaps.extend([(0,a,b),(1,a,b)])
                jumps.extend([(0,a,1,a,3),(0,b,1,b,4)])
                C['third-bin split with guarded correction'] += 1
            else:
                C['third-bin activation directly connected'] += 1
            free_check(signs, order, gaps, jumps, 0, 1)

# Test the permutation reduction under its stated exclusions.
def longest(p, direction):
    ranks = []
    for i,x in enumerate(p):
        ranks.append(1+max([ranks[j] for j,y in enumerate(p[:i])
                            if direction*(x-y) > 0] or [0]))
    return max(ranks or [0])


for n in range(1,9):
    for p in permutations(range(n)):
        L = longest(p,1)
        if L <= 2:
            assert 2*longest(p,-1) >= n
            C['two decreasing classes'] += 1
            continue
        inc = [(i,j) for j in range(n) for i in range(j) if p[i] < p[j]]
        if any(j < k and p[l] < p[i] for i,j in inc for k,l in inc):
            C['two reversed ranges excluded'] += 1
            continue
        if any(max(sum(p[u]<p[i] for u in range(i+1,j)),
                   sum(p[u]>p[j] for u in range(i+1,j))) > 4 for i,j in inc):
            C['five untouched rows excluded'] += 1
            continue
        a = min(i for i,j in inc)
        b = max(j for i,j in inc if i == a)
        d = max(j for i,j in inc)
        c = min(i for i,j in inc if j == d)
        assert a <= c <= b <= d
        assert longest(p[:a]+p[d+1:],1) <= 1
        for i,j in ((a,b),(c,d)):
            q = tuple(x for x in p[i:j+1] if p[i]<=x<=p[j])
            assert longest(q,-1) <= 5 and len(q)+8 >= j-i+1
        assert n <= 11*max(longest(p,1),longest(p,-1))+16
        C['covering-pair lemma on permutations'] += 1

# Rank and scale costs with the enlarged bin count.
for beta in (F(1,80),F(1,800),F(1,80000)):
    for eps in (0,beta/10**6):
        k = 4*beta+2*eps
        q = beta/4
        assert 3*k+1-20*beta <= 1-beta/50
        assert 3*k+3*q <= 1-beta/50
        assert 1-q <= 1-beta/50
        assert max(1-beta/150,2*k)+3*eps < 1-beta/160
        assert 1-4*beta > 3*eps
        C['enlarged bin exponent checks'] += 1

print('Exact activation and moving-end topology, finite controls')
for k,v in sorted(C.items()): print(f'{k}  {v}')
print('All assertions passed')
