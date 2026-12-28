"""Test the three-unit signed gap, endpoint counts and nonbacktracking flows."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

stats = Counter()


def verify(n, edges, full):
    if not any(w < 0 for u, v, w in edges):
        return
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    # Enumerate actual simple cycles to test the signed input.
    num = 0
    for root in range(n):
        todo = [(root, 1 << root, 0)]
        while todo:
            u, seen, total = todo.pop()
            for v, w in adj[u]:
                if v == root and seen.bit_count() >= 3:
                    if total + w < 3:
                        return
                    num += 1
                elif v > root and not (seen >> v & 1):
                    todo.append((v, seen | 1 << v, total + w))
    h = [sum(w < 0 for v, w in row) for row in adj]
    S = {i for i in range(n) if not h[i] or len(adj[i]) < 3}
    heavy = [(u, v) for u, v, w in edges if w < 0]
    t = len(S)
    assert 2 * len(heavy) <= t * (t - 1) and n <= t * t
    stats["graphs"] += 1
    stats["cyclic"] += bool(num)
    stats["active_hubs"] += sum(len(adj[i]) > 3 for i in range(n) if i not in S)

    all_paths = {}
    for start in range(n):
        todo = [(start, -1, False, (start,))]
        while todo:
            u, previous, bare, order = todo.pop()
            assert (start, u) not in all_paths
            all_paths[start, u] = order
            for v, w in adj[u]:
                if v == previous or (bare and w > 0):
                    continue
                assert v not in order
                todo.append((v, u, w > 0, order + (v,)))
    stats["paths"] += len(all_paths) - n
    mass = sum(len(adj[i]) + h[i] if i in S else max(0, len(adj[i]) - 3*h[i])
               for i in range(n))
    assert mass >= 2 and 2**sum(h[i] for i in range(n) if i not in S) <= (mass-1)**mass
    if not full:
        return
    # Compute unit charges using complete physical terminal paths.
    records = {}
    for x, y in combinations(S, 2):
        route = all_paths.get((x, y))
        if route and not (set(route[1:-1]) & S):
            records[x, y] = {tuple(sorted(e)) for e in zip(route, route[1:])}
    counts = [sum(e in path for path in records.values()) for e in heavy]
    assert min(counts) > 0
    for path in records.values():
        assert sum(F(1, c) for c, e in zip(counts, heavy) if e in path) <= 1
    # Reconstruct the actual probability flow, testing all row masses.
    incoming, emitted, rows = Counter(), Counter(), {}
    for u, N in enumerate(adj):
        a, d = h[u], len(N)-h[u]
        for v, w in N:
            b = 2 if w < 0 else 1
            row = {}
            if u not in S:
                c = min(F(1, a), F(2, d)) if d else F(0)
                for j, p in N:
                    if j != v and (w < 0 or p < 0):
                        size = c if w*p < 0 else (2-d*c)/(a-1)
                        if size:
                            row[j] = size / b
                if w < 0:
                    assert max(row.values()) <= F(3, 4)
            rows[v, u] = row
            emitted[u, v] = b*(1-sum(row.values(), F(0)))
    assert sum(emitted.values()) == mass
    for (x, y), m in emitted.items():
        if not m:
            continue
        todo = [(x, y, m)]
        while todo:
            u, v, f = todo.pop()
            incoming[u, v] += f
            for t, prob in rows[u, v].items():
                todo.append((v, t, f*prob))
    for u, v, w in edges:
        assert incoming[u, v] == incoming[v, u] == (2 if w < 0 else 1)
    stats["full_flow_checks"] += 1


def main():
    assert __debug__
    pairs = list(combinations(range(5), 2))
    for choices in product((0, 1, -1), repeat=len(pairs)):
        verify(5, [(u,v,w) for (u,v),w in zip(pairs, choices) if w], False)
    print("Five-site edge colorings including absent edges", 3**len(pairs))
    print(dict(stats))
    stats.clear()
    rng = Random(6417)
    for _ in range(2500):
        n = rng.randrange(5, 22)
        # A spanning tree, then a few extra edges.
        E = {(rng.randrange(i), i) for i in range(1, n)}
        for _ in range(rng.randrange(6)):
            E.add(tuple(sorted(rng.sample(range(n), 2))))
        verify(n, [(u,v,rng.choice((1,1,1,1,-1,-1,-2))) for u,v in sorted(E)], True)
    print("Tree-plus-chord inputs", 2500)
    print(dict(stats))
    assert stats["cyclic"] and stats["active_hubs"]


if __name__ == "__main__":
    main()
