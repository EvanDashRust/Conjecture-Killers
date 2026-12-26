"""Controls for uniform_arms.md. Python 3.10+, standard library only."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def groups(J, I):
    todo = set(I)
    while todo:
        root = todo.pop()
        comp = {root}
        stack = {root}
        while stack:
            row = J[stack.pop()] & todo
            todo -= row
            stack.update(row)
            comp.update(row)
        yield comp


def eligible_tips(J, V):
    return {i for i in V if all(len(G) % 2 == 0 for G in groups(J, V-{i}))}


def by_parity(J):
    return [eligible_tips(J, cells)
            for cells in groups(J, J) if len(cells) % 2]


def tip_graph(D):
    return {i: {j for j in D if i != j and D[i] & D[j]} for i in D}


def unmatched(J, V):
    if not V:
        yield set()
        return
    i = min(V)
    for Y in unmatched(J, V-{i}):
        yield Y | {i}
    for j in V & J[i]:
        yield from unmatched(J, V-{i, j})


def lists_test():
    opts = [set(S) for k in range(3) for S in combinations(range(4), k)]
    total = count = 0
    for m in range(1, 7):
        for Q in combinations_with_replacement(range(len(opts)), m):
            D = {i: opts[z] for i, z in enumerate(Q)}
            if any(sum(j in row for row in D.values()) > 3 for j in range(4)):
                continue
            J = tip_graph(D)
            E = by_parity(J)
            predicted = {tuple(sorted(Y)) for Y in product(*E)}
            actual = [tuple(sorted(Y)) for Y in unmatched(J, set(J))]
            assert min(map(len, actual)) == len(E)
            assert predicted == {Y for Y in actual if len(Y) == len(E)}
            total += 1
            count += len(actual)
    print('list systems', total, 'matchings', count)


def quota_test():
    # Check the two obstruction types on all nonempty multiset
    # families of up to five nonempty neighborhoods on four roots.
    tests = Counter()
    masks = range(16)
    for t in range(1, 6):
        for H in combinations_with_replacement(range(1, 16), t):
            forced = [sum(X & e == e for e in H) for X in masks]
            for free in masks:
                delta = [c-(X & free).bit_count() for X, c in enumerate(forced)]
                positive = [X for X in masks if delta[X] > 0]
                large = max(delta) >= 3
                separate = any(not X & Y for X, Y in combinations(positive, 2))
                fits = any(all(delta[X] <= 2*int(bool(X & 1 << i)) for X in positive)
                           for i in range(4))
                assert fits == (not large and not separate)
                tests[large, separate] += 1
    print('quota tests by (large, disjoint)', sorted(tests.items()))


EDGES = [
    (0, 25), (0, 29), (0, 49), (1, 2), (1, 9), (1, 45), (2, 3), (2, 15),
    (3, 22), (3, 41), (4, 5), (4, 26), (4, 49), (5, 12), (5, 39), (6, 7),
    (6, 19), (6, 34), (7, 8), (7, 32), (8, 9), (8, 24), (9, 10), (10, 16),
    (10, 35), (11, 12), (11, 24), (11, 37), (12, 19), (13, 14), (13, 36),
    (13, 38), (14, 21), (14, 30), (15, 40), (15, 44), (16, 20), (16, 48),
    (17, 18), (17, 21), (17, 42), (18, 19), (18, 28), (20, 39), (20, 45),
    (21, 46), (22, 28), (22, 37), (23, 27), (23, 29), (23, 38), (24, 36),
    (25, 33), (25, 41), (26, 30), (26, 40), (27, 28), (27, 41), (29, 48),
    (30, 31), (31, 32), (31, 35), (32, 33), (33, 34), (34, 42), (35, 36),
    (37, 38), (39, 40), (42, 43), (43, 44), (43, 47), (44, 45), (46, 47),
    (46, 49), (47, 48)
]


def cycles(G, lengths):
    def walk(P):
        if len(P) in lengths and P[0] in G[P[-1]] and P[1] < P[-1]:
            yield P
        if len(P) == max(lengths):
            return
        for v in G[P[-1]]:
            if v > P[0] and v not in P:
                yield from walk(P+[v])
    for v in G:
        yield from walk([v])


def length_two(G):
    n = len(G)
    # Gauss-Jordan elimination on the physical adjacency matrix.
    rows = [sum(1 << j for j in G[i]) | (1 << (i+n)) for i in G]
    for i in G:
        z = next(j for j in range(i, n) if rows[j] >> i & 1)
        rows[z], rows[i] = rows[i], rows[z]
        for j in G:
            if j != i and rows[j] >> i & 1:
                rows[j] ^= rows[i]
    mask = (1 << n)-1
    assert all(rows[i] & mask == 1 << i for i in G)
    sizes = []
    for v in G:
        S = {i for i in G if rows[i] >> (n+v) & 1}
        assert {i for i in G if len(G[i] & S) % 2} == {v}
        sizes.append(sum(bool(G[i] & S) for i in S))
    assert min(sizes) > 0
    print('nonsingular adjacency, unit right sides', len(sizes),
          'minimum nonisolated sites in a support', min(sizes))


def length_four(G):
    A = {0, 1, 5, 28, 31}
    owner = {i: v for v in A for i in G[v]}
    B = set(owner)
    assert len(B) == 3*len(A) and not B & A
    D = {i: G[i]-B-A for i in B}
    J = tip_graph(D)
    E = by_parity(J)
    assert len(E) == 1 and E[0]
    print('four-edge branches', sorted(A), 'tip component sizes',
          sorted(len(C) for C in groups(J, J)), 'exposable tips', sorted(E[0]))
    # Find one actual pairing independently, then lift its donor squares.
    def match(V):
        if not V:
            return []
        i = min(V)
        for j in sorted(J[i] & V):
            other = match(V-{i, j})
            if other is not None:
                return [(i, j)]+other
        return None

    K = {v: set() for v in A}
    lifts = {}
    private = set(A)
    for i, j in match(B-{min(E[0])}):
        a, b = owner[i], owner[j]
        c = min(D[i] & D[j])
        assert a != b and b not in K[a]
        assert not private & {i, j, c}
        private.update([i, j, c])
        K[a].add(b)
        K[b].add(a)
        lifts[a, b] = [a, i, c, j]
        lifts[b, a] = [b, j, c, i]
    assert sorted(map(len, K.values())) == [2, 3, 3, 3, 3]
    print('four-edge paths', sorted(L+[b] for (a, b), L in lifts.items() if a < b))
    actual = []
    for C in cycles(K, {4}):
        P = [v for i, a in enumerate(C) for v in lifts[C[i-1], a]]
        assert len(P) == len(set(P)) == 16
        assert all(v in G[P[i-1]] for i, v in enumerate(P))
        actual.append(P)
    assert actual
    print('lifted squares', len(actual), 'one physical cycle', actual[0])


def control():
    G = {i: set() for i in range(50)}
    for a, b in EDGES:
        G[a].add(b)
        G[b].add(a)
    assert all(len(V) == 3 for V in G.values())
    assert not any(cycles(G, {3, 4, 8}))
    for pair in combinations(G, 2):
        assert len(list(groups(G, set(G)-set(pair)))) == 1
    print('three-connected cubic order 50, no 3, 4 or 8 cycle')
    length_two(G)
    length_four(G)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    control()
    lists_test()
    quota_test()
