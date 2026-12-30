"""Finite independent checks for first_bare_rung.md. Python 3.10+. No packages."""
from collections import Counter
from itertools import combinations, product

def items(mask):
    while mask:
        one = mask & -mask
        yield one.bit_length() - 1
        mask ^= one

def hit(g, starts, cut=0):
    seen = 0
    todo = starts & ~cut
    while todo:
        u = todo & -todo
        seen |= u
        todo = (todo | g[u.bit_length()-1]) & ~(seen | cut)
    return seen

def graphs(n, fixed):
    pairs = [p for p in combinations(range(n),2) if p not in fixed]
    for pattern in range(1 << len(pairs)):
        g = [0] * n
        for i,j in fixed + [pairs[r] for r in items(pattern)]:
            g[i] |= 1 << j
            g[j] |= 1 << i
        yield g

def near_cuts():
    # The first return is 0 1 2 3 4. Site 5 is another terminal,
    # site 6 may be a further terminal or internal.
    counts = Counter()
    for g in graphs(7, [(0,1),(1,2),(2,3),(3,4)]):
        for a in (49,113):
            def separates(c,w):
                return hit(g,g[w] | (1<<w),c) & a == 0
            for w in (1,2):
                if w == 2 and g[1] != 5:
                    continue
                for i,j in combinations(range(7),2):
                    c = (1<<i)|(1<<j)
                    if not separates(c,w):
                        continue
                    assert i in range(w) and w < j <= 4
                    assert separates(1 | (1<<j),w)
                    u = hit(g,1<<w,1|(1<<j))
                    assert not (u & a) and not (u & (31 ^ ((1<<j)-1)))
                    assert (u & ((1<<j)-2)) == ((1<<j)-2)
                    counts[w,i] += 1
    assert all(counts[z] > 0 for z in ((1,0),(2,0),(2,1)))
    return sorted(counts.items())

def lengths(g,s,t,cut=0):
    def step(x,seen):
        if x == t:
            yield seen.bit_count()-1
            return
        for u in items(g[x] & ~(seen | cut)):
            yield from step(u,seen | (1<<u))
    return set(step(s,1<<s))

def square(g):
    return any((u&v).bit_count() >= 2 for u,v in combinations(g,2))

def octagon(g):
    n = len(g)
    if n < 8:
        return False
    # test each edge on a potential 8-cycle by deleting one endpoint
    # from the continuation to a different neighbor
    for s in range(n-7):
        for u,v in combinations(items(g[s] >> (s+1) << (s+1)),2):
            if 6 in lengths(g,u,v,(2<<s)-1):
                return True
    return False

def folds():
    # Labeled folded units on up to five internal vertices.
    # Exterior x,t,z have no edges among them and U is connected.
    out = Counter()
    for r in range(1,6):
        for g0 in graphs(r,[]):
            if hit(g0,1) != (1<<r)-1 or square(g0):
                continue
            poss = [a for a in range(1,1<<r)
                    if all((a&b).bit_count() < 2 for b in g0)]
            for x,t,z in product(poss,repeat=3):
                if any((u&v).bit_count()>=2 for u,v in combinations((x,t,z),2)):
                    continue
                g = g0 + [x,t,z]
                for j,mask in enumerate((x,t,z),r):
                    for u in items(mask):
                        g[u] |= 1<<j
                if min(g[u].bit_count() for u in range(r))<3 or octagon(g):
                    continue
                # Nothing from U may be attached behind at most two sites.
                bad = False
                for m in range(1,1<<r):
                    fringe = 0
                    for u in items(m):
                        fringe |= g[u]
                    if (fringe & ~m).bit_count()<3:
                        bad = True
                        break
                if bad:
                    continue
                q = z.bit_count()
                out[q] += 1
                l = lengths(g,r,r+1,1<<(r+2))
                change = any(abs(i-j) in (1,2) for i,j in combinations(l,2))
                if q<=2 and not change:
                    assert max(l)<=q+1
                if q>=2:
                    assert lengths(g,r,r+2) & {1,2,4,8}
                    if max(l)>=4 and not change:
                        assert max(x.bit_count(),t.bit_count())<=2
    return sorted(out.items())

if __name__ == "__main__":
    print("two-cuts checked by (inner site, incoming cut site):",near_cuts())
    print("bare folds checked by degree of z:",folds())
