"""Finite geometry of local_steiner. Tests isolation, with no degree input."""
from collections import Counter, deque
from random import Random
rng = Random(640076)
C = Counter()


def edge(g, x, y):
    g.setdefault(x, set()).add(y)
    g.setdefault(y, set()).add(x)


for test in range(160):
    L = rng.randint(190, 540)
    T = set(range(L+1))
    G = {}
    for x in range(L):
        edge(G, x, x+1)
    cap = rng.randint(150, 460)
    for _ in range(65):
        u = rng.randrange(L)
        v = min(L, u+rng.randint(1, 16))
        # Restoring any selection cannot shorten the terminal distance.
        p = u
        for j in range(v-u-1+rng.randint(0, 4)):
            q = len(G)
            edge(G, p, q)
            p = q
        edge(G, p, v)
    for _ in range(3):
        u = rng.randrange(1, L)
        for j in range(rng.randint(1, 2*cap)):
            edge(G, u, len(G))
    mass = Counter()
    own = {}
    dist = {p: 0 for p in T}
    cand = {p: {p} for p in T}
    Q = deque(sorted(T))
    while Q:
        p = Q.popleft()
        for q in G[p]:
            if q not in dist:
                dist[q] = dist[p]+1
                Q.append(q)
                cand[q] = set()
            if dist[q] == dist[p]+1:
                cand[q].update(cand[p])
    for p in G:
        v = rng.choice(sorted(cand[p]))
        C['ties'] += len(cand[p]) > 1
        mass[v] += 1
        own[p] = v
    cut = [0]
    acc = 0
    for v in range(1, L):
        acc += mass[v]
        if acc >= cap:
            cut.append(v)
            acc = 0
            C['large single loads'] += mass[v] >= cap
    cut.append(L)
    assert len(cut)-2 <= len(G)//cap
    seen = set()
    for a, b in zip(cut, cut[1:]):
        assert sum(mass[x] for x in range(a+1, b)) < cap
        C['segments'] += 1
        r = rng.randint(5, 11)
        if b-a <= 8*r:
            continue
        K = set(range(a+2*r, b-2*r+1))
        front = set(range(a+3*r, b-3*r+1))
        for _ in range(r//2):
            front = {w for x in front for w in G[x]} - K - T
            K.update(front)
        assert all(a < y < b for x in K for y in cand[x])
        assert len(K) < cap and not K & seen
        seen.update(K)
        C['isolated centers'] += 1
        C['off-tree assignments'] += len(K-T)
assert C['large single loads'] and C['ties'] and C['off-tree assignments']
for k in sorted(C):
    print(k, C[k])
