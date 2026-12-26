"""Check fourfold lifts directly on labelled circles. Python 3.10+, assertions on."""
from collections import Counter
from itertools import combinations


def link(g, x, y):
    assert y not in g[x] and x != y
    g[x].add(y)
    g[y].add(x)


def physical(W):
    labels = [x for w in W for x in w]
    n = len(labels)
    G = [set() for _ in range(2*n)]
    rings = []
    groups = {}
    i = 0
    for w in W:
        T = list(range(i, i+len(w)))
        rings.append(T)
        for u, v in zip(T, T[1:]+T[:1]):
            link(G, u, v)
        i += len(w)
    for i, x in enumerate(labels):
        groups.setdefault(x, []).append(i+n)
        link(G, i, i+n)
    for T in groups.values():
        assert len(T) == 3
        for u, v in combinations(T, 2):
            link(G, u, v)
    assert all(len(r) == 3 for r in G)
    return G, rings, labels, groups


def cycles(G, D):
    cap = max(D)

    def rec(P):
        if len(P) in D and P[0] in G[P[-1]] and P[1] < P[-1]:
            yield P
        if len(P) < cap:
            for i in G[P[-1]]:
                if i > P[0] and i not in P:
                    yield from rec(P+[i])

    for i in range(len(G)):
        yield from rec([i])


def check(W, plan):
    G, rings, labels, groups = physical(W)
    assert not any(cycles(G, {4, 8}))
    n = len(labels)
    K = [set() for _ in groups]
    ends = {}
    centers = set()

    def keep(i, j):
        x, y = labels[i], labels[j]
        assert j in G[i]
        link(K, x, y)
        ends[x, y] = i
        ends[y, x] = j

    for T, (i, active) in zip(rings, plan, strict=True):
        T = T[i:]+T[:i]
        if len(T) % 2:
            if active:
                keep(T[0], T[1])
                keep(T[0], T[-1])
                centers.add(T[0])
                T = T[2:-1]
            else:
                T = T[1:]
        for j in range(0, len(T), 2):
            keep(T[j], T[j+1])
    assert sum(max(0, 3-len(r)) for r in K) <= 1
    counts = Counter()
    for Q in cycles(K, {4, 8, 16, 32}):
        h = len(Q)
        b = sum(ends[x, Q[i-1]] == ends[x, Q[(i+1) % h]] for i, x in enumerate(Q))
        assert h >= 4*b
        add = 3*b
        P = []
        for i, x in enumerate(Q):
            u, v = ends[x, Q[i-1]], ends[x, Q[(i+1) % h]]
            P.append(u)
            if u == v:
                assert u in centers
                continue
            P.append(u+n)
            if add:
                (z,) = set(groups[x])-{u+n, v+n}
                P.append(z)
                add -= 1
            P.extend([v+n, v])
        assert add == 0 and len(P) == len(set(P)) == 4*h
        assert all(v in G[u] for u, v in zip(P, P[1:]+P[:1]))
        counts[h, b] += 1
    print('ring orders', list(map(len, W)), 'physical n', len(G),
          'degrees', sorted(Counter(map(len, K)).items()),
          'lifts by (h,b)', sorted(counts.items()))


def missed(p, S):
    Z = [i for i, x in enumerate(p) if x not in S]
    if not Z:
        return len(p) % 2
    return sum((v-u) % 2 == 0 for u, v in zip(Z, Z[1:]+[Z[0]+len(p)]))


def obstruction():
    W = [tuple(map(int, t)) for t in ('14140', '501034', '2523253')]
    G, _, _, _ = physical(W)
    assert any(cycles(G, {8}))
    scores = Counter(sum(missed(p, S) for p in W)
                     for t in range(1, 7) for S in combinations(range(6), t))
    assert scores == {2: 10, 3: 23, 4: 14, 5: 7, 6: 7, 7: 2}
    print('nonempty subsets by unavoidable omissions', sorted(scores.items()))


def positive():
    # Two centers at the same label, and one omission at that label.
    words = [tuple(i*d % 7 for i in range(7)) for d in [1, 2, 3]]
    check(words, [(0, True), (0, False), (0, True)])
    words = [(0, 1, 2, 3, 4, 5, 6), (0, 2, 4, 1, 6, 7, 5),
             (0, 3, 5, 2, 7), (1, 3, 6, 4, 7)]
    check(words, [(0, True), (0, False), (1, True), (0, False)])
    check(words, [(1, True), (3, False), (1, True), (0, False)])
    # Label 30 links three circles and has equal neighbors in every occurrence.
    base = [0, 7, 4, 5, 7, 8, 1, 3, 4, 6, 9, 7, 6, 8, 5, 6, 3, 2,
            1, 9, 2, 5, 3, 0, 1, 4, 2, 8, 9, 0]
    words = [[i+10*j for i in base]+[30] for j in range(3)]
    check(words, [(2, True)]*3)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    positive()
    obstruction()
