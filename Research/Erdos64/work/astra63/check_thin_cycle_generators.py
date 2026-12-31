"""Geometric and numerical controls for thin_cycle_generators.md.

Positive integer edge lengths stand for subdivisions. A synthetic tail
from a terminal to a cycle site has private internal vertices. The drawn
graphs need not meet any dyadic hypothesis.
"""
from random import Random
from heapq import heappush, heappop
from math import sqrt

rng = Random(31122026)


def distance(G, starts, forbidden=()):
    d = [10**18] * len(G)
    prv = [-1] * len(G)
    h = []
    for x in starts:
        d[x] = 0
        heappush(h, (0, x))
    while h:
        D, a = heappop(h)
        if d[a] != D:
            continue
        for b, p in G[a]:
            if b not in forbidden and D + p < d[b]:
                d[b], prv[b] = D + p, a
                heappush(h, (d[b], b))
    return d, prv


def trial():
    k = rng.randrange(1, 5)
    # Consecutive cycle sites on this mesh represent equally subdivided arcs.
    # Mesh width chosen so the actual center radius r below is integral in
    # mesh units, keeping the center and both arc boundaries explicit.
    m = 4000 * k * k
    G = [[] for _ in range(m + 2)]
    s, t = m, m + 1

    def edge(a, b, p):
        G[a].append((b, p))
        G[b].append((a, p))

    for i in range(m):
        edge(i, (i + 1) % m, 1)
    for _ in range(150):
        a, b = rng.sample(range(m), 2)
        gap = min(abs(a - b), m - abs(a - b))
        edge(a, b, rng.randint((gap + k - 1) // k, gap + 1))
    # At either star only one tip may have a cheap spoke. All other
    # spokes there cost >= m/(2k), implying k-stretch of the full rim.
    common = rng.randrange(m)
    for root in (s, t):
        labels = rng.sample(range(m), 7)
        if common not in labels and rng.randrange(2):
            labels[0] = common
        for i, pos in enumerate(labels):
            edge(root, pos, rng.randint(1 if i == 0 else m // (2 * k), m))
    _, a, b = min((u + v, i, j)
                  for i, u in G[s] for j, v in G[t] if i != j)
    direction = 1 if (b - a) % m >= m // 2 else -1
    length = (direction * (b - a)) % m
    mid = length // 2
    arc = [(a + j * direction) % m for j in range(length + 1)]
    r = m // (1000 * k)
    c, x, y = arc[mid], arc[mid - r], arc[mid + r]
    tails, _ = distance(G, [s, t, a, b])
    assert tails[c] * 32 * k >= m
    F = {s, t} | set(arc[:mid - r] + arc[mid + r + 1:])
    DX, prv = distance(G, [x], F)
    assert DX[y] <= 2 * r
    D, _ = distance(G, F | {x, y})
    hdist = 0
    w = y
    while w != x:
        hdist = max(hdist, D[w])
        w = prv[w]
        assert w >= 0 and w not in F
    # Also check the interior of each subdivided shortcut: its interior
    # is private, so the largest distance on one such edge follows from
    # the endpoint distances and its length.
    # Edges on the marked prefix and suffix end at a site already in F.
    w = y
    while w != x:
        z = prv[w]
        edge_length = DX[w] - DX[z]
        hdist = max(hdist, (D[w] + D[z] + edge_length) // 2)
        w = z
    assert hdist + 1 >= r / k
    return hdist


print("synthetic tail and rail layouts", len([trial() for _ in range(64)]))

count = 0
for _ in range(100000):
    U = rng.randrange(1, 10000)
    T = rng.randrange(64 * U, 500 * U)
    m = rng.randrange(2 * T + 1, 1000 * T)
    x = rng.randrange(1, m // 2 + 1)
    y = m - x
    # The strict inequality only lowers the maximum possible r.
    r = int(x * sqrt(2 * U / m))

    def V(q):
        return q - 4 * sqrt(U) * min(q / sqrt(T), sqrt(q))

    assert r < x
    assert V(x + r) + V(y + r) <= V(m) + 1e-4
    count += 1
print("upper rounding checks of split potential", count)
