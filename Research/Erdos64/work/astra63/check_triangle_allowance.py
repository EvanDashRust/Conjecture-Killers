"""Check physical path systems in the triangle-allowance reduction."""
from collections import Counter, defaultdict
from itertools import combinations, product


def closed(G, max_size):
    def walk(P):
        if len(P) >= 3 and P[0] in G[P[-1]] and P[1] < P[-1]:
            yield tuple(P)
        if len(P) < max_size:
            for u in G[P[-1]]:
                if u > P[0] and u not in P:
                    yield from walk(P+[u])
    for x in G:
        yield from walk([x])


def paths(n, a, b):
    # Include the zero turn.
    if a == b:
        return [[a]]
    T = []
    for d in (1, -1):
        P = [a]
        while P[-1] != b:
            P.append((P[-1]+d) % n)
        T.append(P)
    return T


def edge(G, a, b):
    assert a != b and b not in G[a]
    G[a].add(b)
    G[b].add(a)


def build(polygons, seams):
    G = {(i, j): set() for i, n in enumerate(polygons) for j in range(n)}
    for i, n in enumerate(polygons):
        if n != 1:
            for j in range(n):
                edge(G, (i, j), (i, (j+1) % n))
    for a, b in seams:
        edge(G, a, b)
    return G


def verify(n, m, direct, retained, attachments, inner, propagation):
    G = build([5]*n+[3]*m, direct+attachments+inner)
    assert all(len(row) == 3 for row in G.values())
    assert not any(len(C) in (4, 8) for C in closed(G, 8))
    names = [v for v, w in attachments]
    neighbor = {v: w[0] for v, w in attachments}
    if propagation:
        short = {u for u in names if sum(w == neighbor[u] for w in neighbor.values()) > 1}
        minus = set(short)
        plus = set()
        adjacent = {frozenset([x[0], y[0]]) for x, y in inner}
        while True:
            k = len(minus)+len(plus)
            plus.update([x for x in names if any(x[0] == y[0] and
                         (x[1]-y[1]) % 5 in [2, 3] for y in minus)])
            minus.update([x for x in names if any(
                frozenset([neighbor[x], neighbor[y]]) in adjacent for y in plus)])
            assert plus.isdisjoint(minus)
            if k == len(minus)+len(plus):
                break
        print('short contacts', len(short), 'final minus', len(minus), 'plus', len(plus))
    else:
        assert len(set(neighbor.values())) == len(names)
        assert all((i, 1) in names and (i, 4) in names for i in range(n))

    def vertex(v):
        i, j = v
        group = [0, 0, 1, 2, 2] if propagation and direct else [0, 1, 1, 2, 2]
        return i, (group[j] if i < n else 0)

    ends = {}
    for a, b in retained+attachments+inner:
        x, y = vertex(a), vertex(b)
        assert (x, y) not in ends
        ends[x, y] = a
        ends[y, x] = b
    K = build([3]*n+[1]*m, [(vertex(a), vertex(b)) for a, b in retained+attachments+inner])
    assert sum(max(0, 3-len(R)) for R in K.values()) <= 1

    def lift(C):
        L = len(C)
        h = next(j for j in range(L) if C[j-1][0] != C[j][0])
        Q = C[h:]+C[:h]
        visits = []
        block = defaultdict(list)
        i = 0
        while i < L:
            j = i
            while j+1 < L and Q[j+1][0] == Q[i][0]:
                j += 1
            v = Q[i][0]
            a, b = ends[Q[i], Q[i-1]], ends[Q[j], Q[(j+1) % L]]
            opts = [[(v, k) for k in P] for P in paths(5 if v < n else 3, a[1], b[1])]
            block[v].append(len(visits))
            visits.append(opts)
            i = j+1

        # Sum actual site counts on disjoint choice lists, processing a
        # whole block at once so two visits cannot overlap.
        selected = {0: {}}
        for v, inds in block.items():
            fresh = {}
            for choices in product(*(visits[i] for i in inds)):
                w = sum(map(len, choices))
                if len({x for P in choices for x in P}) != w:
                    continue
                for k, prior in selected.items():
                    fresh[k+w] = prior | dict(zip(inds, choices))
            selected = fresh
        assert 2*L in selected, Q
        P = [x for i in range(len(visits)) for x in selected[2*L][i]]
        assert len(P) == len(set(P)) == 2*L
        assert all(y in G[P[j-1]] for j, y in enumerate(P))
        return sum(len(r) == 2 for r in block.values())

    counts = Counter()
    for C in closed(K, 1 << (len(K).bit_length()-1)):
        h = len(C)
        if not h & (h-1):
            counts[h, lift(C)] += 1
    assert counts
    print('physical order', len(G), 'smaller order', len(K),
          'cycles by (smaller length, repeated sites)', sorted(counts.items()))
    return counts


def circle(n, m):
    return [((n+i, 2), (n+(i+1) % m, 1)) for i in range(m)]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    n, m = 6, 12
    keep = [((i, 0), (i+3, 0)) for i in range(3)]
    direct = keep+[((i, 2), ((i+1) % n, 3)) for i in range(n)]
    D = [(2, 4), (3, 1), (1, 1), (3, 4), (4, 4), (5, 4), (0, 1),
         (2, 1), (4, 1), (5, 1), (1, 4), (0, 4)]
    verify(n, m, direct, keep, [(x, (n+i, 0)) for i, x in enumerate(D)], circle(n, m), False)

    n, m = 5, 13
    direct = [((i, 0), ((i+1) % n, 4)) for i in range(n)]
    D = [(2, 1), (4, 2), (1, 3), (3, 3), (4, 3), (0, 1), (2, 2), (1, 1),
         (3, 2), (0, 3), (2, 3), (1, 2), (4, 1), (0, 2), (3, 1)]
    V = [(n, 1)]+[(n+i, 0) for i in range(m)]+[(n+m-1, 2)]
    verify(n, m, direct, [], list(zip(D, V)), circle(n, m)[:-1], True)

    n, m = 2, 10
    attach = [((i % 2, (2*(i//2)) % 5), (n+i, 0)) for i in range(m)]
    hits = verify(n, m, [], [], attach, circle(n, m), True)
    assert any(repeated for length, repeated in hits)
