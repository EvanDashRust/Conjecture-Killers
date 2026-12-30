"""Finite controls for polynomial_band.md. Standalone, without a solver."""
from itertools import combinations, product
from random import Random
from collections import deque

rng = Random(2026515)


def strings():
    n = 0
    for P in (6, 10, 16, 32):
        for count in range(1, 3*P + 1):
            # Generate menus with the margin p >= 2d+3 and a unit pair.
            terms = []
            for j in range(count):
                d = rng.randint(1, (P-3)//2)
                p = rng.randint(2*d+3, P)
                unit = rng.randint(d, p-1)
                terms.append({d, unit, unit+1, p})
            u = min(P, count)
            fixed = 2*P+count+5
            lo = fixed + sum(min(a) for a in terms)
            hi = fixed + sum(max(a) for a in terms)
            mask = 1 << fixed
            for a in terms:
                prior = mask
                mask = 0
                for v in a:
                    mask |= prior << v
            if count > u:
                assert all((mask>>t) & 1 for t in range(lo+u*P, hi-u*P+1))
            assert hi-2*lo >= sum(max(a)-2*min(a)-1 for a in terms)-2*P-5
            n += 1
    print("independent strings", n)


def ball(adj, x, r):
    seen = {x}
    todo = deque([(x, 0)])
    while todo:
        u, d = todo.popleft()
        if d < r:
            for v in adj[u] - seen:
                seen.add(v)
                todo.append((v, d+1))
    return seen


def residual():
    # Local neighborhoods of incidence graphs of projective planes.
    n = 0
    for p in [2, 3, 5, 7]:
        V = list(product(range(p), repeat=3))
        pts = [x for x in V if next((y for y in x if y), 0) == 1]
        m = len(pts)
        adj = [set() for _ in range(2*m)]
        for i, x in enumerate(pts):
            for j, y in enumerate(pts):
                if sum(a*b for a, b in zip(x, y)) % p == 0:
                    adj[i].add(m+j)
                    adj[m+j].add(i)
        assert all(len(a) == p+1 for a in adj)
        for v in range(m):
            for a, b in combinations(sorted(adj[v]), 2):
                old = {v} | (adj[v] - {a, b})
                hit = {x for z in old for x in adj[z]} - old
                assert a in hit and b in hit
                assert all(len(adj[x] & old) == 1 and adj[x].isdisjoint(hit) for x in hit)
                W = [z-old for z in adj]
                assert all(len(ball(W, z, 2)) >= 5 for z in hit)
                n += 1
    print("two retained directions after star deletion", n)


def parts():
    checks = 0
    for _ in range(1500):
        n = rng.randrange(5, 35)
        w = [[0]*n for i in range(n)]
        adj = [set() for i in range(n)]
        for i in range(1, n):
            parent = rng.randrange(i)
            adj[i].add(parent)
            adj[parent].add(i)
            v = rng.choice([0, 0, 1, 4, 5, 18, 29])
            for j in range(i):
                w[j][i] = w[i][j] = w[parent][j]+v
        tips = rng.sample(range(n), rng.randint(1, n))
        A = rng.randint(1, 12)
        seeds = []
        for t in tips:
            if all(w[t][s] > 4*A for s in seeds):
                seeds.append(t)
        col = [min(seeds, key=lambda s: (w[i][s], s)) for i in range(n)]
        for s in seeds:
            part = {i for i in range(n) if col[i] == s}
            assert sum(len(adj[i] & part) for i in part) == 2*(len(part)-1)
        for i, j in combinations(tips, 2):
            if col[i] == col[j]:
                assert w[i][j] <= 8*A
        checks += 1
    print("Voronoi tree systems with zero-length ties", checks)


if __name__ == "__main__":
    strings()
    residual()
    parts()
