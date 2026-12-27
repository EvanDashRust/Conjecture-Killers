"""Finite checks of the period-three proof. Run with assertions."""
from collections import Counter
from itertools import combinations, permutations, product
from functools import lru_cache


def power(x):
    return x >= 4 and x & (x-1) == 0


@lru_cache(None)
def hits(h,t):
    m = 1
    for j in range(h):
        a,b = (3,4) if j < t else (2,5)
        m = m << a | m << b
    return any(m >> (1 << j) & 1 for j in range(2,(5*h).bit_length()))


def arithmetic():
    misses = set()
    for h in range(3,1025):
        for phase in range(3):
            k = sum((i+phase)%3 == 0 for i in range(h-1))
            for t in (k,k+1):
                if not hits(h,t):
                    misses.add((h,t))
    assert misses == {(3,0),(5,1)}
    print("Periodic first returns through 1024",sorted(misses))
    for h in (3,4,5,6,8):
        print("All misses at",h,[t for t in range(h+1) if not hits(h,t)])


def good(a,b):
    return (a-b) % 5 in (1,4)


def switches():
    checked = 0
    for a,b,c,d in permutations(range(5),4):
        if good(a,b) and good(c,d):
            s, = set(range(5)) - {a,b,c,d}
            cross = ({(s-1)%5,(s+1)%5},{(s-2)%5,(s+2)%5})
            assert all(len(pair & {a,b}) == 1 for pair in cross)
            assert not cross[0] & cross[1]
            for h,other in ((6,[4,1,1,1]),(10,[4,4,4,1,1,1,2,2])):
                assert power(h + 3 + sum(other))
                checked += 1
    print("Cross-pairings and closing costs",checked)


def cycles(g):
    for s in g:
        def extend(p):
            for w in g[p[-1]]:
                if w == s:
                    if len(p) >= 3 and p[1] < p[-1]:
                        yield p
                elif w > s and w not in p:
                    yield from extend(p + (w,))
        yield from extend((s,))


@lru_cache(None)
def socket_orders(d):
    if not d:
        return [()]
    return [p for p in permutations(range(5),d)
            if not p[0] and (d == 1 or p[1] in (1,2))]


def graph_control(g,orders,simple,hist):
    s = {v:dict(zip(sorted(g[v]),c)) for v,c in zip(g,orders)}
    pos = {v:{i:w for w,i in c.items()} for v,c in s.items()}
    bans = set()
    sig = {v:1 for v in g}
    triangles = set()
    for c in simple:
        h = len(c)
        bad = [i for i,v in enumerate(c)
               if not good(s[v][c[i-1]],s[v][c[(i+1)%h]])]
        if hits(h,len(bad)):
            return
        if h == 3 and not bad:
            if triangles.intersection(c):
                return
            triangles.update(c)
            for i,v in enumerate(c):
                sig[v] = 1 if (s[v][c[(i+1)%h]] - s[v][c[i-1]])%5 == 1 else -1
        if h == 5:
            i, = bad
            bans.add((c[i],frozenset([c[i-1],c[(i+1)%5]])))
    hist["quotient survivors"] += 1
    phys = {i:set() for i in range(5*len(g))}
    def edge(x,y):
        phys[x].add(y)
        phys[y].add(x)
    for v in g:
        for i in range(5):
            edge(5*v+i,5*v+(i+1)%5)
        for u in g[v]:
            if u > v:
                edge(5*v+s[v][u],5*u+s[u][v])
    # A forest of pentagons has only bridges between pieces.
    if (simple or len(g) <= 5) and any(power(len(c)) for c in cycles(phys)):
        return
    hist["physical survivors"] += 1
    assert 3*len(bans) <= len(g)
    aux = []
    used = set()
    for x in g:
        for y in g[x]:
            if y <= x:
                continue
            a = pos[x].get((s[x][y]-sig[x])%5)
            b = pos[y].get((s[y][x]-sig[y])%5)
            if a is None or b is None:
                continue
            assert a != b
            for q in [(a,x),(b,y)]:
                assert q not in used
                used.add(q)
            aux.extend([(a,x,y,b),(b,y,x,a)])
    loss = sum(5-len(row) for row in g.values())
    assert len(aux) >= 5*len(g)-3*loss
    dep = {e:set() for e in aux}
    for e,f in product(aux,repeat=2):
        v = e[-1]
        if v == f[0] and e[-2] != f[1] and not good(s[v][e[-2]],s[v][f[1]]):
            if (v,frozenset((e[-2],f[1]))) not in bans:
                dep[f].add(e)
                hist["allowed directed steps"] += 1
    rank = {}
    while dep:
        e = next((k for k,v in dep.items() if not v),None)
        assert e is not None
        rank[e] = len(rank)
        del dep[e]
        for row in dep.values():
            row.discard(e)
    arriving = Counter(e[-1] for e in aux if rank[e] > rank[e[::-1]])
    for v in g:
        assert arriving[v] <= 2+sum(q == v for q,_ in bans)
    assert len(g) <= 9*loss
    hist["oriented three-edge paths"] += len(aux)


def enumerate_hosts(n):
    pairs = list(combinations(range(n),2))
    hist = Counter()
    for mask in range(1 << len(pairs)):
        g = {v:set() for v in range(n)}
        for i,(u,v) in enumerate(pairs):
            if mask >> i & 1:
                g[u].add(v)
                g[v].add(u)
        cs = list(cycles(g))
        if any(len(c)==4 for c in cs):
            continue
        for orders in product(*(socket_orders(len(g[v])) for v in g)):
            hist["assignments after square filter"] += 1
            graph_control(g,orders,cs,hist)
    print("Quotient order",n,dict(sorted(hist.items())))


def longer_controls():
    # A tree makes every seam a bridge. Fix a 24-site path with prescribed
    # periodic transitions so the test includes nontrivial directed walks.
    hist = Counter()
    n = 24
    g = {i:set() for i in range(n)}
    for i in range(1,n):
        g[i-1].add(i)
        g[i].add(i-1)
    orders = [(0,)] + [(0,(1,4,2)[i%3]) for i in range(n-2)] + [(0,)]
    graph_control(g,orders,[],hist)
    assert hist['allowed directed steps'] >= 12
    print("Long chain",dict(sorted(hist.items())))
    # The intersection of the two fives is the path 0,1,2.
    # The outer six has consecutive turns, with opposite exceptional ends.
    g = {i:set() for i in range(7)}
    for p in [(0,1,2),(0,3,4,2),(0,5,6,2)]:
        for x,y in zip(p,p[1:]):
            g[x].add(y)
            g[y].add(x)
    hist = Counter()
    cs = list(cycles(g))
    for orders in product(*(socket_orders(len(g[v])) for v in g)):
        graph_control(g,orders,cs,hist)
    print("Two overlapping fives",dict(sorted(hist.items())))
    assert hist['physical survivors'] > 0


if __name__ == "__main__":
    longer_controls()
    arithmetic()
    switches()
    for n in range(1,6):
        enumerate_hosts(n)
