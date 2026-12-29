"""Independent finite checks of flexible_cost.md."""
from itertools import combinations, permutations
from random import Random
from collections import Counter


def supports(n,perm,g,out):
    edges = list(zip(range(n-1),range(1,n))) + list(zip(perm,perm[1:]))
    size = len(edges)
    price = [1+g.randrange(12) for e in edges]
    at = [[i for i,e in enumerate(edges) if v in e] for v in range(n)]
    low = {(v,j,k):g.randint(1,20) for v in range(n) for j,k in combinations(at[v],2)}
    charge = [w+500 for w in price]

    def conn(mask):
        active = [i for i in range(size) if mask>>i & 1]
        x = set(edges[active[0]])
        while True:
            old = len(x)
            for i in active:
                a,b = edges[i]
                if a in x or b in x:
                    x.update((a,b))
            if len(x)==old:
                return x if all(a in x for a,b in (edges[i] for i in active)) else None

    def min_circuit(m):
        i = (m & -m).bit_length()-1
        start,u = edges[i]
        def walk(prev,u,remain,cost,seen):
            if not remain:
                if u==start:
                    d = low[(u,*sorted((prev,i)))]
                    yield cost+4*d+int(u not in seen)
                return
            for j in at[u]:
                if remain>>j & 1:
                    v = sum(edges[j])-u
                    d = low[(u,*sorted((prev,j)))]
                    yield from walk(j,v,remain^(1<<j),cost+4*(d+price[j])+int(u not in seen),seen|{u})
        return min(walk(i,u,m^(1<<i),4*price[i],set()))

    f = {0:0}
    dist = {(v,v):0 for v in range(n)}
    cycles = []
    sets = {0:set(range(n))}
    for mask in range(1,1<<size):
        verts = conn(mask)
        if not verts:
            continue
        sets[mask] = verts
        deg = [sum((mask>>j)&1 for j in row) for row in at]
        if any(d%2 for d in deg):
            continue
        cost = min_circuit(mask)
        out['supports'] += 1
        if max(deg)<=2:
            cycles.append((mask,verts,4*sum(c for i,c in enumerate(charge) if mask>>i & 1)))
        for a,b in permutations(verts,2):
            dist[a,b] = min(dist.get((a,b),cost),cost)
        x = mask
        while x:
            f[x] = min(f.get(x,cost),cost)
            x = (x-1) & mask
    for cycle,ends,bill in cycles:
        for t in sets.keys() & f.keys():
            if cycle&t:
                continue
            for i in range(size):
                if cycle>>i&1 and set(edges[i])&sets[t]:
                    assert f[t]<=f[t|(1<<i)]<=f[t]+bill
                    out['increments']+=1
        for a in range(n):
            for x,y in permutations(ends,2):
                if (a,x) in dist:
                    assert dist[a,y] <= dist[a,x]+bill
                    out['restricted tours']+=1
    out['path pairs']+=1


def reference(g,out):
    # Four times all fractional references, and C_i,B_i of arbitrary signs
    # relative to their paired baseline, with m no greater than A and C.
    for b in (6,9,18,41,113):
        for _ in range(30):
            n = 1000*b*b + 1
            diffs = [1]+list(range(0,b-3,2))+list(range(0,3-b,-2))
            data = []
            remaining = n
            while remaining:
                k = g.randint(1,remaining)
                d = g.choice(diffs)
                while True:
                    a,c = g.randint(1,b),g.randint(1,b)
                    if 1<=a+d<=b and 1<=c+2-d<=b:
                        break
                if (c-a)%2:  # use a fallback with common parity and a valid difference
                    a=c=d=1
                m = min(a,c)
                m -= 2*g.randint(0,(m-1)//2)
                data.append((k,d,a,c,m))
                remaining -= k
            center = pairs = 0
            for k,d,a,c,m in data:
                step = a+c+1-2*m
                take = min(k//2,max(0,(n-4*center+4*step-1)//(4*step)))
                center += take*step
                pairs += take
            assert 4*center >= n and 4*center < n+8*b
            assert (pairs*4-abs(4*center-n))*8*b>=n
            out['minima-centered progression tests'] += 1


if __name__=='__main__':
    assert __debug__
    out = Counter()
    g = Random(413)
    for n in range(2,6):
        for p in permutations(range(n)):
            supports(n,p,g,out)
    reference(g,out)
    for k,v in out.items():
        print(k,v)
