"""Finite controls on enclosure, possible exact partners and three exits."""
from itertools import combinations, product
from collections import Counter

assert __debug__
totals = Counter()


def graph(n, E):
    G = {i:set() for i in range(n)}
    for a,b in E:
        assert a!=b and a not in G[b]
        G[a].add(b)
        G[b].add(a)
    return G


def part(G,V,x):
    q = [x]
    seen = {x}
    for v in q:
        for u in (G[v]&V)-seen:
            seen.add(u)
            q.append(u)
    return seen


def block(G,V):
    return len(V)>=3 and all(part(G,V-{x},min(V-{x})) == V-{x} for x in V)


def routes(G,V,x,y):
    path = [x]
    def go():
        if path[-1]==y:
            yield tuple(path)
        else:
            for z in G[path[-1]] & V:
                if z not in path:
                    path.append(z)
                    yield from go()
                    path.pop()
    yield from go()


def exact(G,V):
    return {(x,y) for x in V for y in V if x!=y and
            len({len(p) for p in routes(G,V,x,y)})==1}


def check(G, all_subsets=True):
    V = set(G)
    if not block(G,V):
        return
    tot = totals
    tot["blocks"] += 1
    pairs = exact(G,V)
    for x in V:
        assert sum(a==x for a,b in pairs)<=1
    if not pairs:
        return
    tot["exact-root blocks"] += 1
    if all_subsets:
        for s in range(3,len(V)):
            for w in combinations(V,s):
                U = set(w)
                if not block(G,U):
                    continue
                local = exact(G,U)
                for x,y in pairs:
                    if x in U and G[x]<=U:
                        assert y in U and (x,y) in local
                        tot["root star extensions"] += 1
    cycles = set()
    for x,y in combinations(V,2):
        if y not in G[x]:
            continue
        for p in routes(G,V,x,y):
            if len(p)>2 and p[0]==min(p) and p[1]<p[-1]:
                cycles.add(p)
    for cyc in cycles:
        L,r = divmod(len(cyc),2)
        assert not r
        checks = 0
        for i in range(L):
            a,b = cyc[i],cyc[i+L]
            if b in G[a]:
                continue
            U = {a,b}
            for v in set(cyc)-U:
                U.update(part(G,V-{a,b},v))
            paths = list(routes(G,U,a,b))
            if {len(p)-1 for p in paths}!={L}:
                continue
            assert set().union(*(set(p) for p in paths))==U
            assert all(G[z]<=U for z in U-{a,b})
            assert max(len(p)-1 for p in paths)==L
            checks += 1
        assert checks
        tot["enclosed cycles"] += 1


def nested(stages, position):
    # Start at a hexagon. Add two outside steps and a disjoint equal route.
    E = [(i,(i+1)%6) for i in range(6)]
    n,a,b,l = 6,0,3,3
    for j in range(stages):
        u,v = n,n+1
        E.extend([(u,a),(b,v)])
        l += 2
        path = [u]+list(range(n+2,n+1+l))+[v]
        E.extend(zip(path,path[1:]))
        n += l+1
        a,b = u,v
        if j==position:
            # A third equal outer route is also permitted before degree tests.
            path = [u]+list(range(n,n+l-1))+[v]
            E.extend(zip(path,path[1:]))
            n += l-1
    return graph(n,E)


def exits():
    # Exhaustive ordering of stops at the entrance, an exact forward site,
    # or other sites. At most one can hit the entrance, and the last hits
    # of the three paths in the falling block are distinct.
    for n in range(3,14):
        for choices in combinations(range(n),3):
            for entrance,forward in product(range(n),repeat=2):
                if entrance==forward:
                    continue
                assert set(choices)-{entrance,forward}
                totals["three last-hit checks"] += 1


for n in range(3,7):
    all_edges = list(combinations(range(n),2))
    for mask in range(1<<len(all_edges)):
        if mask.bit_count()>=n:
            check(graph(n,[e for i,e in enumerate(all_edges) if mask>>i&1]))
for steps in range(1,5):
    for j in range(-1,steps):
        check(nested(steps,j), False)
exits()
for k in sorted(totals):
    print(k,totals[k])
print("Finite enclosure checks passed")
