"""Rotation tests. Run with assertions next to apex32.txt, Python 3.10+."""
from collections import Counter
from itertools import combinations
from pathlib import Path


def edge(a, b):
    return (a, b) if a < b else (b, a)


def graph(vertices, edges):
    g = {a: set() for a in vertices}
    for a, b in edges:
        assert a != b
        g[a].add(b)
        g[b].add(a)
    return g


def edges(g):
    return {edge(a, b) for a in g for b in g[a]}


def used(P):
    return {edge(a, b) for a, b in zip(P, P[1:])}


def orbit(g, P):
    seen = set()
    todo = {P}
    pivots = set()
    while todo:
        Q = todo.pop()
        if Q in seen:
            continue
        seen.add(Q)
        choices = g[Q[-1]]-{Q[-2]}
        assert len(choices) == 2
        for y in choices:
            pivots.add(y)
            i = Q.index(y)
            Q1 = Q[:i+1]+Q[i+1:][::-1]
            if Q1 not in seen:
                todo.add(Q1)
    common = set.intersection(*map(used, seen))
    active = set.union(*map(used, seen))-common
    return seen, active, pivots


def hamilton(g, P):
    if len(g) == len(P):
        yield P
    for z in g[P[-1]]-set(P):
        yield from hamilton(g, P+(z,))


def cap_test():
    stats = Counter()
    for row in Path(__file__).with_name('apex32.txt').read_text().splitlines():
        if not row.startswith('G '):
            continue
        _, N, *masks = map(int, row.split()[1:])
        assert N == len(masks)
        V = range(1, N)
        G = {i: {j for j in V if masks[i] >> j & 1} for i in V}
        B = {i for i in V if len(G[i]) == 2}
        assert len(B) == 3 and all(w in G[z] for w in G for z in G[w])
        stats[N-1, 'history'] += 1
        for x in B:
            u, v = sorted(B-{x})
            if u in G[v]:
                continue
            H = graph(V, edges(G) | {(u, v)})
            for P in hamilton(H, (x,)):
                stats[N-1, 'path'] += 1
                if (u, v) not in used(P):
                    continue
                stats[N-1, 'link'] += 1
                states, active, _ = orbit(H, P)
                assert active != edges(G) or not all((u, v) in used(Q) for Q in states)
    assert sum(stats[n, 'history'] for n in [3, 7, 15]) == 9
    print('no classified 3-port supports the orbit', sorted(stats.items()))


def components(g, V):
    left = set(V)
    while left:
        C = {left.pop()}
        todo = set(C)
        while todo:
            v = todo.pop()
            added = g[v] & left
            C.update(added)
            todo.update(added)
            left -= added
        yield C


def perfect(g, V):
    if not V:
        return True
    x = min(V)
    return any(perfect(g, V-{x, y}) for y in g[x] & V)


def inspect(g, P):
    states, active, pivots = orbit(g, P)
    V = {i for e in active for i in e}
    F = graph(V, active)
    assert P[0] not in V and len(V) % 2 == 1
    assert len(list(components(F, V))) == 1
    assert all(len(F[i]) in (2, 3) for i in V)
    B = {i for i in V if len(F[i]) == 2}
    common = set.intersection(*map(used, states))
    L = graph(g, common)
    assert all(len(L[i]) == (int(i in B) if i in V else 1 if i == P[0] else 2) for i in g)
    assert len(B) % 2 == 1
    covered = set()
    for Q in states:
        z = Q[-1]
        omitted = active-used(Q)
        H = graph(V, omitted)
        assert all(len(H[i]) == 1+(i == z) for i in V)
        for t in H[z]:
            M = omitted-{edge(t, z)}
            S = graph(V, M)
            assert all(len(S[i]) == (i != t) for i in V)
            covered |= M
    assert covered == active
    tight = []
    for k in range(len(V)//2+1):
        for U in combinations(V, k):
            U = set(U)
            parts = list(components(F, V-U))
            q = sum(len(C) % 2 for C in parts)
            assert q <= k+1
            if q == k+1:
                assert q == len(parts)
                assert not (U & pivots)
                assert not any(F[v] & U for v in U)
                tight.append((U, parts))
    for U, parts in tight:
        if any(U < A for A, _ in tight):
            continue
        assert all(perfect(F, C-{v}) for C in parts for v in C)
        for C in parts:
            d = sum(len(F[v] & U) for v in C)+len(B & C)
            if d != 3 or len(C) == 1:
                continue
            if len({e for e in edges(g) if len(set(e) & C) == 1}) != 3:
                continue
            for e in active:
                if len(set(e) & C) == 1:
                    for Q in states:
                        if e not in used(Q):
                            assert Q[-1] not in C
                            inds = [Q.index(x) for x in C]
                            assert max(inds)-min(inds)+1 == len(C)
    return len(B), len(states), len(tight)


def rooted():
    # A path 0,...,n-1, plus every simple completion on these sites
    # with a leaf at zero and all other sites cubic.
    def complete(n, spare, added):
        if not spare:
            yield graph(range(n), used(range(n)) | added)
            return
        a, *rest = spare
        for b in set(rest):
            if b <= a+1 or (a, b) in added:
                continue
            R = rest.copy()
            R.remove(b)
            yield from complete(n, R, added | {(a, b)})
    for n in [6, 8, 10]:
        stats = Counter()
        S = T = 0
        for g in complete(n, list(range(1, n)) + [n-1], set()):
            b, s, t = inspect(g, tuple(range(n)))
            stats[b] += 1
            S += s
            T += t
        print('order', n, 'completions by b', sorted(stats.items()),
              'states', S, 'tight sets', T)


def cycle_lengths(g):
    sizes = set()
    def extend(P):
        for v in g[P[-1]]:
            if v == P[0] and len(P) >= 3:
                sizes.add(len(P))
            if v > P[0] and v not in P:
                extend(P+(v,))
    for x in g:
        extend((x,))
    return sorted(sizes)


def small_model():
    P = (0, 1, 2, 3, 8, 9, 4, 5, 10, 11, 12, 13, 14, 6, 7)
    active = {(1, 2), (2, 3), (6, 7), (4, 5), (1, 7), (3, 6), (2, 5), (4, 7)}
    E = active | used(P)
    g = graph(P, E)
    states, F, _ = orbit(g, P)
    assert active == F
    assert len(states) == 8
    assert inspect(g, P)[0] == 5
    sizes = cycle_lengths(g)
    assert all(k & (k-1) for k in sizes)
    sites = set(range(8, 15))
    near = {Q[-2] for Q in states} & sites
    assert near == {8, 9, 10, 14}
    for v, w in combinations(sorted(sites), 2):
        if w not in g[v]:
            assert any(not k & (k-1) for k in cycle_lengths(graph(P, E | {(v, w)})))
        if all(abs(Q.index(v)-Q.index(w)) >= 2 for Q in states):
            R = graph(P+(15,), E | {(v, 15), (w, 15)})
            assert any(not k & (k-1) for k in cycle_lengths(R))
    print('two fixed links', len(states), 'states, cycle lengths', sizes,
          'penultimate sites in links', sorted(near), 'legal internal chords or 2-ears 0')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    cap_test()
    rooted()
    small_model()
