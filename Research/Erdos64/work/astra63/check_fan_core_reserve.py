"""Finite edge-level checks for fan_core_reserve section 4.

The controls vary the reserve orientation and the moving contact roles.
Every abstract cross passage here has a separate open vertex. Occupied
same-arm options keep that single rail in the synthetic instance.
"""
from collections import defaultdict
from itertools import combinations, product

X, Y, Z = "XYZ"
names = {X, Y, Z}
end = "v"
A = {a: [(a, j) for j in range(11)] + [end] for a in names}
starts = {A[a][0] for a in names}
exits = [1, 2, 9, 10]
reserved = "reserved"
all_tips = [A[a][i] for a in sorted(A) for i in exits] + [end]


def join(*pieces):
    Q = pieces[0]
    for P in pieces[1:]:
        assert Q[-1] == P[0]
        Q += P[1:]
    return Q


def R(a, b):
    return [a, reserved, b]


def route(active, p, q):
    # Orient the first contact on a participating arm if possible.
    for a in A:
        if p in A[a] and q in A[a]:
            i, j = sorted((A[a].index(p), A[a].index(q)))
            D = join(A[a][:i + 1], R(A[a][i], A[a][j]), A[a][j:])
            if a in active and (i > 7 or j < 3) and len(active) == 2:
                b, = names - active
            else:
                b = min(active - {a})
            return join(D, A[b][::-1])
    if p[0] not in active:
        p, q = q, p
    a, i = p
    b, j = q
    c, = names - {a, b}
    if b in active:
        prefixes = (i < 3) != (j < 3)
    else:
        prefixes = i > 7
    if prefixes:
        return join(A[a][:i + 1], R(p, q), A[b][:j + 1][::-1])
    return join(A[a][:i + 1], R(p, q), A[b][j:], A[c][::-1])


def test(active, p, q, i, j):
    Q = route(active, p, q)
    assert len(Q) == len(set(Q))
    occ = frozenset(a for a in active if (a, 5) in Q)
    assert len(occ) in (1, 2) and occ < active
    for a in occ:
        assert {(a, k) for k in range(2, 9)} <= set(Q)
    graph = defaultdict(set)

    def edge(u, v):
        assert u != v and u not in graph[v]
        graph[u].add(v)
        graph[v].add(u)

    for x, y in zip(Q, Q[1:]):
        if (x != end and y != end and x != reserved and y != reserved
                and x[0] == y[0] and x[0] in occ
                and 2 <= min(x[1], y[1]) < 8
                and abs(x[1] - y[1]) == 1):
            continue
        edge(x, y)
    # Early guard at 3, working turn at 5, restoring guard at 7.
    companion = set()
    if len(occ) == 2:
        companion.add(min(active - {i, j}))
    B = {i} | companion
    C = {j} | companion
    for old, new, level in [(set(occ), B, 3), (B, C, 5), (C, set(occ), 7)]:
        for a in old:
            edge((a, level - 1), (a, level))
        for a in new:
            edge((a, level), (a, level + 1))
        if old != new:
            a, = old - new
            b, = new - old
            edge((a, level), level)
            edge(level, (b, level))
        assert level != 5 or (i == j and old == new) or (i in old - new and j in new - old)
    tips = {Q[0], Q[-1]}
    assert len(tips) == 2 and tips == starts.intersection(graph)
    assert graph[reserved] == {p, q}
    for x, adj in graph.items():
        assert len(adj) == 2 - (x in tips)
    U = set()
    todo = [Q[0]]
    while todo:
        x = todo.pop()
        if x not in U:
            U.add(x)
            todo.extend(graph[x] - U)
    assert U == set(graph)
    return len(occ)


if __name__ == "__main__":
    counts = defaultdict(int)
    for a in [set(pair) for pair in combinations(sorted(names), 2)] + [names]:
        for p, q in combinations(all_tips, 2):
            for i, j in product(a, a):
                counts[len(a), test(a, p, q, i, j)] += 1
    print("participating axes, occupied axes, successful layouts")
    for k in sorted(counts):
        print(*k, counts[k])
    print("total", sum(counts.values()))
