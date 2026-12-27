"""Seven-cluster closure, socket menus, and price controls for six_clusters.md."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


BANK = {
    'T': '01 12 20',
    'P': '01 12 23 34 40',
    'X': '01 12 23 34 40 25 56 60',
    'R2': '01 12 20 13 34 45 50',
    'R4': '01 12 20 13 34 45 50 46 63',
    'R5': '01 12 20 13 34 45 50 26 64',
    'R6': '01 12 20 13 34 45 50 56 67 73',
}
TURNS = {
    'P': {'p': '01 12 23 34 04', 't': '02 03 13 14 24'},
    'X': {'a': '34 56', 'b': '13 14 15 16', 'c': '35 46', 'd': '36 45'},
    'R2': {'r': '23 25', 's': '24', 'a': '34 45', 'w': '35'},
    'R4': {'h': '25 56', 'v': '26'},
    'R5': {'h': '35 36 56'},
    'R6': {'k': '24', 'u': '26 27', 'e': '46 47', 'g': '67'}
}
A = {'p': [2, 5], 't': [3, 4], 'a': [2, 5, 6], 'b': [3, 4, 6, 7],
     'c': [3, 5, 6], 'd': [4, 5, 7], 'r': [3, 4, 5, 6], 's': [4, 5],
     'w': [3, 4, 5], 'h': [3, 4, 5, 6, 7], 'v': [4, 5, 6, 7],
     'k': [4, 5, 7, 8], 'u': [4, 5, 6, 7, 8], 'e': [3, 4, 6, 7, 8],
     'g': [2, 5, 6, 7]}
NORMAL = 'abrhue'


def edge(i, j):
    return (min(i, j), max(i, j))


def read(row):
    return {edge(int(x), int(y)) for x, y in row.split()}


def graph(E):
    G = [set() for _ in range(1+max(max(z) for z in E))]
    for i, j in E:
        assert i != j
        G[i].add(j)
        G[j].add(i)
    return G


def paths(G, a, b):
    def grow(P):
        if P[-1] == b:
            yield P
        else:
            for y in G[P[-1]]-set(P):
                yield from grow(P+[y])
    return grow([a])


def dyadic(k):
    return k >= 4 and not k & (k-1)


def cycles(G):
    for i in range(len(G)):
        for j in G[i]:
            if i < j:
                for P in paths(G, i, j):
                    if len(P) > 2 and i == min(P) and P[1] < j:
                        yield P


def isomorphic(G, H):
    if len(G) != len(H):
        return False
    V = range(len(G))

    def mark(K, x):
        return sorted(len(K[y]) for y in K[x])
    candidates = [[y for y in V if mark(H, y) == mark(G, x)] for x in V]

    def rec(phi):
        if len(phi) == len(G):
            return True
        x = min((i for i in V if i not in phi),
                key=lambda i: (-len(G[i] & phi.keys()), len(candidates[i])))
        for y in candidates[x]:
            if y not in phi.values() and all((i in G[x]) == (z in H[y]) for i, z in phi.items()):
                if rec({**phi, x: y}):
                    return True
        return False
    return rec({})


def enlargements(n, k):
    def rec(P, bound):
        if len(P) == k:
            yield {edge(a, b) for a, b in zip(P, P[1:]+P[:1])}
        else:
            for x in range(bound+1):
                if x not in P:
                    yield from rec(P+[x], max(bound, x+1))
    for i in range(n):
        yield from rec([i], n)


def closure():
    graphs = {k: graph(read(s)) for k, s in BANK.items()}
    successful = Counter()
    nraw = nclean = 0
    for name, H in graphs.items():
        assert not any(dyadic(len(P)) for P in cycles(H))
        short = {v for P in cycles(H) if len(P) in (3, 5) for v in P}
        assert len(short) == len(H)
        E = read(BANK[name])
        for k in (3, 5):
            for D in enlargements(len(H), k):
                nraw += 1
                if D <= E:
                    continue
                J = graph(E | D)
                if max(map(len, J)) > 3:
                    continue
                nclean += 1
                if any(dyadic(len(P)) for P in cycles(J)):
                    continue
                which = [j for j, Q in graphs.items() if isomorphic(J, Q)]
                assert len(which) == 1
                successful[name, k, which[0]] += 1
    print('cycle additions', nraw, 'new and subcubic', nclean)
    print('survivors by source, size, target', sorted(successful.items()))


def interval(W):
    return (sum(A[x][0] for x in W), sum(A[x][-1] for x in W))


def outcomes(W):
    S = {0}
    for x in W:
        S = {v+t for v in S for t in A[x]}
    return S


def miss(W):
    return not any(map(dyadic, outcomes(W)))


def menus():
    checks = 0
    for name, turns in TURNS.items():
        G = graph(read(BANK[name]))
        ports = [i for i in range(len(G)) if len(G[i]) == 2]
        for i, j in combinations(ports, 2):
            (t,) = [t for t, row in turns.items() if (i, j) in read(row)]
            assert A[t] == sorted({len(P) for P in paths(G, i, j)})
            assert j in G[i] or set(A[t]) & {3, 4}
            checks += 1
    parallel = {frozenset(W) for W in combinations_with_replacement(A, 2) if miss(W)}
    assert parallel == {frozenset([x, y]) for x in 'pag' for y in 'dsk'}
    print('port pairs', checks, 'parallel types', sorted(''.join(sorted(p)) for p in parallel))


def price_tests():
    nonP = ''.join(x for x in A if x not in 'pt')
    count = Counter()
    for l in range(3, 10):
        solo = {x for x in nonP if miss(x+'p'*(l-1))}
        if l <= 7:
            assert solo == {3: set(), 4: {'c'}, 5: {'b'}, 6: {'s'}, 7: set()}[l]
        for x in nonP:
            assert not miss('t'+x+'p'*(l-2)) or (x == 's' and l == 3)
            assert l == 3 or not miss('tt'+x+'p'*(l-3))
        for r in range(1, l):
            for more in combinations_with_replacement(NORMAL, r):
                S = ''.join(more)+'p'*(l-1-r)
                assert not miss('t'+S)
                count['one t'] += 1
                for x in nonP:
                    W = S+x
                    if miss(W):
                        assert ('s' in W and set(W) <= set('sru')) or (
                            sorted(W) == sorted('sapppp'))
                    count['two or more non-P'] += 1
        for r in range(2, l+1):
            for turns in combinations_with_replacement(NORMAL, r):
                S = ''.join(turns)+'p'*(l-r)
                assert not miss(S)
    for W in ('stb', 'stcppp', 'strppp', 'ttsap'):
        assert not miss(W)
    print('price controls through nine sites', sorted(count.items()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    closure()
    menus()
    price_tests()
