"""Construct an incidence cycle with exactly one forbidden turn; lift physically."""
from collections import Counter
from itertools import combinations
from random import Random


def walk(T, x, y):
    # Tree edges are (U site, U site, label). Return ordered vertices and labels.
    stack = [([x], [])]
    while stack:
        P, L = stack.pop()
        if P[-1] == y:
            return P, L
        for a, b, z in T:
            if P[-1] == a and b not in P:
                stack.append((P+[b], L+[z]))
            if P[-1] == b and a not in P:
                stack.append((P+[a], L+[z]))
    raise AssertionError('disconnected tree')


def region(V, E, root):
    S = {root}
    while True:
        add = {x for a, b, _ in E if a in S or b in S for x in (a, b)}-S
        if not add:
            return S, [e for e in E if e[0] in S]
        S |= add
        assert S <= V


def locate(n, X, F, start):
    # Each F[z] stores the sorted pairs allowed at z.
    V, E = {start}, []
    used = set()
    U = set(range(n))
    while True:
        opt = next(((a, b, z) for z in X if z not in used for a, b in sorted(F[z])
                    if (a in V) != (b in V)), None)
        if opt is None:
            break
        V.update(opt[:2])
        E.append(opt)
        used.add(opt[2])

    def inspect(W, T):
        active = {z for a, b, z in T}
        for z in X:
            if z not in active:
                for a, b in combinations(sorted(W & X[z]), 2):
                    if (a, b) not in F[z]:
                        P, L = walk(T, a, b)
                        return P, L+[z]

    out = inspect(V, E)
    if out:
        return 0, out
    for a, b, z in E:
        rest = [e for e in E if e[2] != z]
        for x in (a, b):
            W, T = region(V, rest, x)
            out = inspect(W, T)
            if out:
                return 1, out
            for w in X[z] & (W-{x}):
                P, L = walk(T, x, w)
                for f in L:
                    swapped = [e for e in T if e[2] != f]+[(x, w, z)]
                    out = inspect(W, swapped)
                    if out:
                        return 2, out
    raise AssertionError('no certificate')


def verify(U, X, F, start):
    assert sum(max(0, 3-sum(v in sites for sites in X.values())) for v in range(U)) <= 2
    for z in X:
        for i in X[z]:
            neighbors = {v for a, b in F[z] if i in (a, b) for v in (a, b) if v != i}
            assert neighbors and neighbors <= X[z]
            assert len(neighbors) > 1 or any(len({e for e in F[z] if v in e}) > 1
                                            for v in neighbors)
            assert not any(pair in F[z] for pair in combinations(sorted(neighbors), 2))
    kind, (P, L) = locate(U, X, F, start)
    assert len(P) == len(set(P)) == len(L) == len(set(L))
    for i, z in enumerate(L):
        pair = tuple(sorted((P[i], P[(i+1) % len(P)])))
        assert set(pair) <= X[z]
        assert (pair in F[z]) == (i < len(L)-1)
    return kind, P, L


def control(rows, n, starts):
    # Sites 0,...,n-1 are the U vertices. Use separate physical pentagons.
    X = {i: set(w) for i, w in enumerate(rows)}
    F = {}
    G = {i: set() for i in range(n+5*len(rows))}

    def add(a, b):
        assert a != b and b not in G[a]
        G[a].add(b)
        G[b].add(a)

    for i, w in enumerate(rows):
        assert len(w) in (3, 4, 5) and len(w) == len(set(w))
        F[i] = {tuple(sorted((u, v))) for j, u in enumerate(w) for k, v in enumerate(w)
                if (k-j) % 5 == 1}
        for j in range(5):
            add(n+5*i+j, n+5*i+(j+1) % 5)
        for j, u in enumerate(w):
            add(u, n+5*i+j)
    stats = Counter()
    for s in starts:
        kind, P, L = verify(n, X, F, s)
        m = len(P)
        D = 1 << (3*m).bit_length()
        assert 3*m < D < 6*m
        long, diagonal = divmod(D-(3*m+1), 3)
        assert diagonal in (0, 1) and long <= m-1
        C = []
        for i, z in enumerate(L):
            C.append(P[i])
            a, b = rows[z].index(P[i]), rows[z].index(P[(i+1) % m])
            arc = (2+diagonal if i == m-1 else 1+3*int(i < long))
            step = 1 if (a+arc) % 5 == b else -1
            assert (a+arc*step) % 5 == b
            C.extend(n+5*z+(a+k*step) % 5 for k in range(arc+1))
        assert len(C) == len(set(C)) == D
        assert all(v in G[C[i-1]] for i, v in enumerate(C))
        stats[kind, D] += 1
        if n == 6:
            assert kind == 2
            print('exchange U order', P, 'labels', L, 'physical cycle', C)
    print('n', n, 'physical order', len(G), 'stage, power', sorted(stats.items()))


def randomized():
    rng = Random(731)
    counts = Counter()
    for n in range(3, 19):
        for _ in range(16):
            # Every translate contains the first three shifts. Some
            # transition graphs are disconnected unions of paths.
            X, F = {}, {}
            for z in range(n):
                w = rng.sample(range(n), rng.randint(3, n))
                w = [(z+j) % n for j in range(3)]+[y for y in w if (y-z) % n >= 3]
                rng.shuffle(w)
                X[z] = set(w)
                p = rng.randrange(3, len(w)-2) if len(w) >= 6 else len(w)
                pairs = []
                for T in [w[:p], w[p:]]:
                    pairs.extend(zip(T, T[1:]))
                    if len(T) > 3 and rng.randrange(2):
                        pairs.append((T[0], T[-1]))
                F[z] = {tuple(sorted(e)) for e in pairs}
            counts[verify(n, X, F, rng.randrange(n))[0]] += 1
    print('general transitions by stage', sorted(counts.items()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    control([[0, 1, 2], [0, 1, 2, 4], [0, 2, 3, 5],
             [1, 3, 4, 5], [3, 4, 5]], 6, [0])
    shifts = [0, 1, 3, 7, 15]
    words = [[(i+d) % 31 for d in shifts[:3+i % 3]] for i in range(31)]
    assert all(len(set(P) & set(Q)) <= 1 for P, Q in combinations(words, 2))
    control(words, 31, range(31))
    randomized()
