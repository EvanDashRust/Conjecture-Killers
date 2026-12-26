"""Physical and symbolic controls for equal_paths.md. Run with assertions."""
from collections import Counter
from itertools import combinations


def insert(g, x, y):
    assert x != y and y not in g[x]
    g[x].add(y)
    g[y].add(x)


def paths(g, u, v):
    def extend(P):
        if P[-1] == v:
            yield P
            return
        for y in sorted(g[P[-1]]-set(P)):
            yield from extend(P+(y,))
    return extend((u,))


def control():
    # Edges of the cubic kernel carry pairs (coefficient of q, constant).
    H = [set() for _ in range(8)]
    price = {}

    def edge(u, v, a, b):
        insert(H, u, v)
        price[u, v] = price[v, u] = (a, b)

    for i in range(3):
        edge(0, 2+2*i, 1, 0)
        edge(1, 3+2*i, 1, 0)
        edge(2+2*i, 3+2*i, 0, 1)
        edge(3+2*i, 2+2*((i+1) % 3), 2, -2)
    shapes = Counter()
    for u in range(8):
        for v, w in combinations(sorted(x for x in H[u] if x > u), 2):
            for P in paths(H, v, w):
                if min(P) > u:
                    Q = (u,)+P+(u,)
                    costs = [price[i, j] for i, j in zip(Q, Q[1:])]
                    shapes[tuple(map(sum, zip(*costs)))] += 1
    assert set(shapes) == {(4, -1), (4, 2), (6, -3), (6, -2), (6, -1),
                           (6, 1), (8, -4), (10, -5)}
    print('kernel cycle counts by (slope, intercept)', sorted(shapes.items()))

    G = [set() for _ in range(8)]
    mid = set()
    for (u, v), (a, b) in price.items():
        if u < v:
            r = 2*a+b
            if r == 2:
                i = len(G)
                if b == -2:
                    mid.add(i)
                G.append(set())
                insert(G, u, i)
                insert(G, i, v)
            else:
                assert r == 1
                insert(G, u, v)
    assert len(G) == 17
    P = [Q for Q in paths(G, 0, 1) if len(Q) == 9]
    assert len(P) == len({Q[1] for Q in P}) == len({Q[-2] for Q in P}) == 3
    ports = [i for i in range(17) if len(G[i]) == 2]
    assert len(ports) == 9 and len(mid) == 3
    count = 0
    for u, v in combinations(ports, 2):
        d = {len(Q)-1 for Q in paths(G, u, v)}
        options = {k for k in range(1, 7)
                   if (k > 1 or v not in G[u])
                   and all(j+k >= 7 and j+k not in (8, 16) for j in d)}
        assert options == ({6} if {u, v} <= mid else set())
        count += len(options)
    print('u,v paths of length 8', len(P), 'port pairs', 36,
          'surviving short returns', count, 'all of length six between connector sites')


def forbidden(g, u, v):
    def rec(P):
        if P[-1] == v:
            return len(P) in {3, 4, 5, 6, 8, 16}
        if len(P) >= 16:
            return False
        return any(rec(P+(y,)) for y in g[P[-1]]-set(P))
    return rec((u,))


def augment(g, first, last):
    # Existing names, then at most one fresh name. Leave the added
    # edges and vertices in place while the generator is suspended.
    def grow(P):
        u = P[-1]
        if u == 8:
            assert len(P) == 9
            yield P
            return
        for v in ([8] if len(P) == 8 else range(len(g)+1)):
            if v in P or (v == 8 and len(P) != 8):
                continue
            if (u == 0 and v in first) or (v == 8 and u in last):
                continue
            new = v == len(g)
            added = v not in g[u]
            if added:
                if len(g[u]) == 3 or (not new and len(g[v]) == 3):
                    continue
                if not new and forbidden(g, u, v):
                    continue
                if new:
                    g.append(set())
                insert(g, u, v)
            yield from grow(P+(v,))
            if added:
                g[u].remove(v)
                g[v].remove(u)
                if new:
                    g.pop()
    return grow((0,))


def generate():
    g = [set() for _ in range(9)]
    for i in range(8):
        insert(g, i, i+1)
    pairs = Counter()
    triples = []
    for P in augment(g, {1}, {7}):
        pairs[len(g)] += 1
        for Q in augment(g, {1, P[1]}, {7, P[-2]}):
            assert len(g) == 17
            triples.append((P, Q))
    assert sum(pairs.values()) == 30 and len(triples) == 2
    print('orders at pair stage', sorted(pairs.items()))
    for P, Q in triples:
        print('paths after fixed 0 to 8', P, Q)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    control()
    generate()
