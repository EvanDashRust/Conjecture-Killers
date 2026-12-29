"""Checks for the two-direction service and price tests. Python 3.10+."""
from collections import Counter
from itertools import product, combinations
from random import Random


def power(x):
    return x >= 2 and x & (x-1) == 0


def images(i, p, K):
    return i+p, i-p+4*K


def test_pair():
    totals = Counter()
    for t in range(9):
        powers = [2**x for x in range(t+1)]
        K = 1 << t
        for i, p, q in product(range(9*K+1), powers, powers):
            pair1, pair2 = images(0, p, K), images(i, q, K)
            count = len(set(pair1+pair2))
            if i or p != q:
                assert count >= 3
            if i == 0 and p != q:
                assert count == 4
            if count < 4:
                D = i+p+q
                assert power(D) and D <= 4*K
            totals[count] += 1
    print("number of distinct images", sorted(totals.items()))


def choose_span(intervals):
    chosen, blocked = [], -1
    for a, b, labels in sorted(intervals, key=lambda x: x[1]):
        if a > blocked:
            chosen.append((a, b, labels))
            blocked = b
    return chosen


def test_conflicts():
    # Two possible bases per physical support, reusing contacts freely.
    rng = Random(51511)
    total = kept = 0
    for _ in range(1000):
        n, K = rng.randint(10, 50), 16
        rows = [(rng.randrange(n), 2**rng.randrange(5), g)
                for g in range(14) for t in range(rng.randint(1, 2))]
        spans = []
        for (x, p, g), (y, q, h) in combinations(rows, 2):
            if g == h:
                continue
            if set(images(x, p, K)).intersection(images(y, q, K)):
                assert power(abs(x-y)+p+q)
                spans.append((min(x, y), max(x, y), {g, h}))
        chosen = choose_span(spans)
        assert all(any(i <= x <= j for a, x, l in chosen) for i, j, _ in spans)
        paid = set()
        for a, b, labs in chosen:
            if not labs & paid:
                paid.update(labs)
        assert 3*(len(paid)//2) >= len(chosen)
        total += len(chosen)
        kept += len(paid)//2
    print("independent spans, retained after support conflicts", total, kept)


def paths(graph, a, b, seen):
    if a == b:
        yield seen
    else:
        for u in graph[a]-seen:
            yield from paths(graph, u, b, seen | {u})


def test_component():
    # All labelled graphs through six vertices, terminals 0 and 1.
    # Test the forced alternatives for a connected open component.
    totals = Counter()
    for n in range(4, 7):
        E = list(combinations(range(n), 2))[1:]  # omit 01
        for v in range(1 << len(E)):
            G = [set() for _ in range(n)]
            for e, (i, j) in enumerate(E):
                if v >> e & 1:
                    G[i].add(j)
                    G[j].add(i)
            if not (G[0] and G[1]):
                continue
            Q = {2}
            while True:
                new = Q | (set().union(*(G[i] for i in Q))-{0, 1})
                if Q == new:
                    break
                Q = new
            if len(Q) < n-2:
                continue
            if any(len(G[i] & G[j]) >= 2 for i, j in combinations(range(n), 2)):
                continue
            visits = list(paths(G, 0, 1, {0}))
            if not visits or len({len(z) for z in visits}) != 1 or len(visits[0]) <= 3:
                continue
            core = set().union(*visits)
            assert len(set.intersection(*visits)-{0, 1}) >= 1
            assert sum(len(G[i] & core) == 2 for i in core-{0, 1}) >= 2
            totals[tuple(sorted((len(G[0]), len(G[1]))))] += 1
    for left, right in product((1, 2, 3), repeat=2):
        G = [{2}, {2}, {0, 1}]
        for side, many in enumerate((left, right)):
            if many == 1:
                continue
            G[side].remove(2)
            G[2].remove(side)
            for _ in range(many):
                a = len(G)
                G[side].add(a)
                G[2].add(a+1)
                G.extend([{side, a+1}, {a, 2}])
        V = list(paths(G, 0, 1, {0}))
        assert len(V) == left*right
        assert len({len(v) for v in V}) == 1 and 2 in set.intersection(*V)
        if left*right != 1:
            assert sum(len(a) == 2 for a in G[2:]) >= 4
            totals[tuple(sorted((left, right)))] += 1
    print("component degree checks", sorted(totals.items()))


if __name__ == "__main__":
    test_pair()
    test_conflicts()
    test_component()
