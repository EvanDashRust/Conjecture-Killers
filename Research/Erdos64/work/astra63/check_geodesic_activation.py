"""Finite controls for the local one-joint argument.

Only the ordinary graph geometry is checked. The synthetic graphs
are not required to satisfy the dyadic exclusions or price theorems.
"""
from collections import deque
from itertools import combinations
from random import Random


def path(G, starts, targets, blocked):
    prev = {x: None for x in starts if x not in blocked}
    queue = deque(prev)
    while queue:
        v = queue.popleft()
        if v in targets:
            P = []
            while v is not None:
                P.append(v)
                v = prev[v]
            return P[::-1]
        for y in G[v]:
            if y not in prev and y not in blocked:
                prev[y] = v
                queue.append(y)
    return []


def connectivity(G):
    for x, y in combinations(G, 2):
        seen = {x, y}
        todo = [next(z for z in G if z not in seen)]
        while todo:
            a = todo.pop()
            if a not in seen:
                seen.add(a)
                todo.extend(G[a] - seen)
        if len(seen) != len(G):
            return False
    return True


def witness(G, s, t, a, u, D):
    def go(s, t, P, used):
        x = P[-1]
        if x == a:
            B = path(G, {t}, D, used | {u})
            return (P, t) if B else None
        for v in G[x] - used - D - {u, t}:
            test = go(s, t, P + [v], used | {v})
            if test:
                return test

    return go(s, t, [s], {s}) or go(t, s, [t], {t})


def check(R, s, t, u, a, D, A=None):
    G = dict(R)
    G[s] = R[s] - {t}
    G[t] = R[t] - {s}
    assert u not in D and a not in D and not D.intersection({s, t})
    assert u in G[a] and D.intersection(G[u])
    assert path(R, {s, t}, {a}, D | {u})
    F = set.union(*(G[v] for v in D)) - D - {u}
    F.update({s, t})
    d = len(path(G, {u}, F, set())) - 1
    if A is None:
        A, t = witness(G, s, t, a, u, D)
    assert A[-1] == a and A[0] != t
    assert D.isdisjoint(A)
    X = path(G, G[u] & D, {t}, set(A) | {u})
    assert X
    Q = A + [u] + X
    assert len(Q) == len(set(Q))
    assert all(b in G[a] for a, b in zip(Q, Q[1:]))
    for j in range(1, d // 2 + 1):
        h = X[j - 1]
        assert h in D
        assert len(path(G, {h}, {u}, set())) - 1 == j
        Z = set(A) | {u, X[0], t}
        assert len(path(G, {h}, Z, set())) - 1 >= j - 1
    return d


def random_checks():
    rng = Random(3112)
    n = 0
    for _ in range(900):
        N = rng.randrange(4, 12)
        G = {i: set() for i in range(N)}
        p = rng.uniform(.5, .86)
        for i, j in combinations(G, 2):
            if rng.random() < p:
                G[i].add(j)
                G[j].add(i)
        if not connectivity(G):
            continue
        for _ in range(20):
            s = rng.randrange(N)
            t = rng.choice(sorted(G[s]))
            u = rng.choice(sorted(set(G) - {s, t}))
            D = set()
            options = set(G[u]) - {s, t}
            for _ in range(rng.randrange(1, N - 2)):
                if not options:
                    break
                x = rng.choice(sorted(options))
                D.add(x)
                options = (options | G[x]) - D - {s, t, u}
            for a in G[u] - D:
                if path(G, {s, t}, {a}, D | {u}):
                    check(G, s, t, u, a, D)
                    n += 1
    print("random admissible sink choices", n)


def long_cases():
    distances = []
    for h in range(8, 81, 3):
        N = 3 * (2 * h + 1)
        G = {i: set() for i in range(N + 1)}

        def edge(a, b):
            G[a].add(b)
            G[b].add(a)

        for i in range(0, N, 3):
            for a, b in combinations(range(i, i + 3), 2):
                edge(a, b)
            if i:
                for j in range(i, i + 3):
                    edge(j, j - 3)
        for j in range(3):
            edge(N, j)
            edge(N, N - 3 + j)
        if h <= 12:
            assert connectivity(G)
        s = 3 * h
        D = set(range(s))
        A = list(range(s, N, 3))
        distances.append(check(G, s, s + 1, N, A[-1], D, A))
    print("long synthetic tubes", len(distances), "d range",
          min(distances), max(distances))


if __name__ == "__main__":
    random_checks()
    long_cases()
