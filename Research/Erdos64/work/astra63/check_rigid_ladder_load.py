"""Checks of the matching partition and the two-cut placement."""
from itertools import combinations, product
from random import Random


def involutions(u):
    if not u:
        yield {}
        return
    a = u[0]
    for b in u[1:]:
        for f in involutions([j for j in u[1:] if j != b]):
            yield {**f, a: b, b: a}


def through(n, adj, rung):
    # Test for a simple cycle through both virtual marks and the selected rung.
    end = n - 1
    a, b = rung
    bits = {frozenset([end, end+n]): 1, frozenset(rung): 2}
    todo = [(0,1,0)]
    while todo:
        x, seen, flags = todo.pop()
        if x == n:
            if flags == 3:
                return True
            continue
        for y in adj[x]:
            if not (seen >> y) & 1:
                todo.append((y, seen | (1<<y), flags | bits.get(frozenset([x,y]),0)))
    return False


def has_cut(n, adj):
    start, end = set([0,n]), set([n-1,2*n-1])
    for i,j in product(range(n),repeat=2):
        if abs(i-j)>1:
            continue
        cut = set([i,n+j])
        if start == cut or end == cut:
            continue
        seen = start-cut
        while True:
            old = len(seen)
            seen.update(set().union(*(adj[k] for k in seen)) - cut)
            if len(seen)==old:
                break
        if not (seen & end):
            return True
    return False


def layouts(n,rng):
    base = [(i,i+n) for i in range(n)]
    base += [(i,i+1) for i in range(2*n-1) if i!=n-1]
    unknown = [pair for pair in combinations(range(2*n),2) if pair not in base]
    assert n == 3 or n == 5
    trial = 0
    failures = 0
    for z in range(1<<len(unknown) if n==3 else 500):
        edges = base.copy()
        if n == 3:
            edges += [pair for i,pair in enumerate(unknown) if z>>i&1]
        else:
            edges += [pair for pair in unknown if rng.random()<.12]
        # Optional off-rail connectors of arbitrary vertex degree.
        for u in ([2*n] if n==3 else range(2*n,2*n+rng.randrange(5))):
            if n==3:
                continue
            edges += [(u,v) for v in range(u) if rng.random()<.22]
        adj = [set() for _ in range(2*n+5)]
        for a,b in edges:
            adj[a].add(b)
            adj[b].add(a)
        trial += 1
        if through(n, adj, (n//2,n+n//2)) or has_cut(n,adj):
            continue
        failures += 1
        # Three ranks do not guarantee flanking rungs strictly inside the
        # boundary pairs. The middle rung can be a bridge after deleting
        # the two boundary pairs' joining edges.
        assert n==3
    return trial, failures


def pairing_rows():
    total = 0
    for m in range(4,11,2):
        for f in involutions(list(range(m))):
            # A pair of marked source gaps always connects to the
            # two specified target gaps in its switched circuits.
            for a,b,c,d in combinations(range(m),4):
                y = [f[x] for x in [a,b,c,d]]
                if min(y)<=d:
                    continue
                if not (max(y[:2])<min(y[2:]) or max(y[2:])<min(y[:2])):
                    continue
                C = [(a,b),(c,d),tuple(sorted(y[:2])),tuple(sorted(y[2:]))]
                C.sort()
                links = {u:v for (_,u),(v,_) in zip(C,C[1:]+C[:1])}
                links.update({v:u for u,v in links.items()})
                seen = []
                x = b
                while not seen or x!=b:
                    seen.append({x,links[x]})
                    x=f[links[x]]
                assert seen[0]=={b,c}
                if len(seen)==2:
                    assert seen[1]=={f[b],f[c]}
                total+=1
    return total


def markers():
    # Index cycle from one first-hit site 0 to the second n+1.
    total = 0
    for r in range(2,6):
        n = 2*r
        for f in involutions(list(range(1,n+1))):
            for mid in range(1,n):
                if not all((x<=mid)!=(y<=mid) for x,y in f.items()):
                    continue
                assert mid==r
                pairs = sorted((x,y) for x,y in f.items() if x<=mid)
                if not all(y>z for (_,y),(_,z) in zip(pairs,pairs[1:])):
                    continue
                assert all(x+y==n+1 for x,y in pairs)
                # Disjoint repeated windows cannot interleave along the two rails.
                for a,b in combinations(range(r),2):
                    x,y = pairs[a]
                    v,w = pairs[b]
                    assert x<v<w<y
                total += 1
    return total


if __name__ == "__main__":
    assert __debug__
    rng = Random(7829102)
    print("paired-source connector tests",pairing_rows())
    print("nested marker divisions",markers())
    print("three ranks (outside flanking condition), trials and exceptions",layouts(3,rng))
    print("five ranks, trials and exceptions",layouts(5,rng))
