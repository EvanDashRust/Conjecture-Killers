"""Matching comparison with four ports."""
from itertools import combinations, product, permutations
from collections import Counter
from functools import lru_cache


def add(g, *paths):
    a = [list(x) for x in g]
    for feet, lengths in paths:
        if len(feet) == 3:
            end = len(a)
            a.append([])
        else:
            end = feet[1]
        for u, length in zip(feet, lengths):
            for _ in range(1, length):
                v = len(a)
                a.append([u])
                a[u].append(v)
                u = v
            assert end not in a[u] and end != u
            a[end].append(u)
            a[u].append(end)
    return tuple(tuple(sorted(r)) for r in a)


def lengths(g, i, j, avoid=0, limit=float("inf"), jump=None):
    def walk(x, seen, d, need):
        seen |= 1 << x
        if x == j:
            if not need:
                yield d
        elif d <= limit:
            if need and x in jump:
                y = jump[0] ^ jump[1] ^ x
                if not seen >> y & 1:
                    yield from walk(y, seen, d, False)
            elif d < limit:
                for y in g[x]:
                    if not seen >> y & 1:
                        yield from walk(y, seen, d+1, need)
    yield from walk(i, avoid, 0, jump is not None)


pairs = ((0,2), (0,3), (1,2), (1,3))


def bounds(g, d, cap, lower):
    high = []
    exact = True
    for ix, (i,j) in enumerate(pairs):
        short = min(lengths(g, i, j, 15 ^ (1 << i) ^ (1 << j)), default=100)
        if short < d[ix]:
            return
        exact &= (short == d[ix])
        high.append(max(lower[ix], max(lengths(g,i,j), default=0)))
    if max(high[0]+high[3], high[1]+high[2]) <= cap:
        return high, exact


def direct(g, u, v, d, cap, high):
    out = []
    for t in range(1, cap):
        if t == 1 and (v in g[u] or {u,v} in ({0,1},{2,3})):
            continue
        if any(z+t in (4,8) for z in lengths(g,u,v,limit=8-t)):
            continue
        if bounds(add(g, ((u,v),(t,))), d, cap, high):
            out.append(t)
    return out


def ears(g, u, v, d, cap, high, audit):
    lo, hi = 1, cap-1
    raised = {}
    if v in g[u] or {u,v} in ({0,1},{2,3}):
        lo = 2
    for ix, (i,j) in enumerate(pairs):
        edge = (u,v)
        h = max(lengths(g,i,j,jump=edge), default=None)
        if h is None:
            continue
        hi = min(hi, cap - high[3-ix] - h)
        if 3-ix in raised:
            hi = min(hi, (cap-h-raised[3-ix])//2)
        raised[ix] = h
        forbidden = 15 ^ (1 << i) ^ (1 << j)
        l = min(lengths(g,i,j,forbidden,jump=edge), default=None)
        if l is not None:
            lo = max(lo, d[ix] - l)
    bad = {z-r for r in lengths(g,u,v,limit=7) for z in (4,8)}
    ok = [t for t in range(lo,hi+1) if t not in bad]
    if audit and ok != direct(g,u,v,d,cap,high):
        raise AssertionError((g,u,v,d,cap,high,ok,direct(g,u,v,d,cap,high)))
    return ok


def graphs(g, d, cap, high, audit, counts):
    @lru_cache(None)
    def choices(u,v):
        counts["feet"] += 1
        return ears(g,u,v,d,cap,high,audit)

    def options(i):
        rest = set(range(len(g))) - {i}
        for v in sorted(rest):
            if 1 in choices(*sorted((i,v))):
                yield ((i,v), (1,))
        for j,k in combinations(sorted(rest),2):
            for x,y,z in product(choices(*sorted((i,j))), choices(*sorted((i,k))),
                                 choices(j,k)):
                a = x+y-z
                if a % 2 == 0 and 0 < a < 2*min(x,y):
                    yield ((i,j,k), (a//2,x-a//2,y-a//2))

    deficits = [i for i,r in enumerate(g) if len(r)<3-(i<4)]
    if deficits:
        opts = min((list(options(i)) for i in deficits), key=len)
    else:
        opts = [opt for i in range(len(g)) for opt in options(i)
                if min(opt[0]) == i]
    for opt in opts:
        yield add(g,opt)


def three(g):
    g = add(g,((0,1),(1,)),((2,3),(1,)))
    for i,j in combinations(range(len(g)),2):
        free = set(range(len(g))) - {i,j}
        queue = [free.pop()]
        while queue:
            for k in g[queue.pop()]:
                if k in free:
                    free.remove(k)
                    queue.append(k)
        if free:
            return False
    return True


def copies(g):
    for a, c, swap in product(range(2), repeat=3):
        ports = [a,1-a,2+c,3-c]
        if swap:
            ports = ports[2:] + ports[:2]
        for internal in permutations(range(4,len(g))):
            order = ports + list(internal)
            yield tuple(tuple(sorted(order.index(v) for v in g[u])) for u in order)


def run(audit):
    counts = Counter()
    kept = set()

    def visit(g):
        counts["states"] += 1
        counts["largest"] = max(len(g), counts["largest"])
        b = bounds(g,d,cap,lower)
        if b is None:
            counts["joint rejection"] += 1
            return
        high, exact = b
        if exact and three(g):
            counts["hits"] += 1
            kept.add(g)
        for child in graphs(g,d,cap,high,audit,counts):
            visit(child)

    for d in product(range(1,4), repeat=4):
        p,q = d[0]+d[3], d[1]+d[2]
        cap = 2*min(p,q)+4
        if p+2*q > cap:
            continue
        lower = (d[3]+q,d[1],d[2],d[0]+q)
        for x,y,z in product(range(cap-p-2*q+1),repeat=3):
            if x+y+z > cap-p-2*q:
                continue
            g = add(((),)*4, ((0,3),(d[1]+x,)), ((3,1),(d[3]+y,)),
                    ((1,2),(d[2]+z,)))
            counts["roots"] += 1
            visit(g)
    print(counts)
    reps = set(min(copies(g)) for g in kept)
    expected = {
        ((2,4),(3,4),(0,4),(1,4),(0,1,2,3)),
        ((2,3),(4,5),(0,4),(0,5),(1,2,5),(1,3,4)),
    }
    print("distinct labelled",len(kept))
    for g in sorted(reps):
        print(g)
    assert reps == expected
    return {h for g in kept for h in copies(g)}


if __name__ == "__main__":
    import sys
    run("--audit" in sys.argv)
