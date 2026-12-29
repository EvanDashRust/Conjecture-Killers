"""Finite checks of the fork and nesting steps, using the standard library."""

from collections import Counter
from itertools import combinations


def graphs(n):
    vertices = set(range(n))
    pairs = list(combinations(sorted(vertices), 2))
    for mask in range(1 << len(pairs)):
        G = [set() for _ in vertices]
        for b, (i, j) in enumerate(pairs):
            if mask >> b & 1:
                G[i].add(j)
                G[j].add(i)
        if reach(G, {0}, set()) == vertices:
            yield G, vertices


def reach(G, starts, removed):
    seen = set(starts)
    stack = list(starts)
    while stack:
        x = stack.pop()
        for y in G[x] - seen - removed:
            seen.add(y)
            stack.append(y)
    return seen


def paths(G, start, targets, forbidden):
    out = set()

    def dfs(x, path):
        if x in targets:
            out.add(frozenset(path - {start}))
            return
        for y in G[x] - path - forbidden:
            dfs(y, path | {y})

    dfs(start, {start})
    return out


def pair(A, B):
    return any(x.isdisjoint(y) for x in A for y in B)


def tests(G, V, counts):
    sides = []
    for t in V:
        R = V - {t}
        while R:
            C = reach(G, {min(R)}, {t})
            sides.append((C, t))
            R -= C
    for (U, t), (W, s) in combinations(sides, 2):
        if U & W and V - (U | W | {s, t}):
            assert U <= W or W <= U
            counts["nested"] += 1
    for size in (1, 2):
        B = set(range(size))
        if size == 2 and 1 not in G[0]:
            continue
        for mask in range(1, 1 << (len(V) - size)):
            T = {x for x in V - B if (mask << size) >> x & 1}
            records = [paths(G, x, T, B - {x}) for x in sorted(B)]
            if not records[0]:
                continue
            combined = set().union(*records)
            if pair(combined, combined):
                assert pair(records[0], combined)
                counts["two departures"] += 1
                continue
            cuts = []
            for t in V - B:
                C = reach(G, B, {t})
                if not C & T:
                    cuts.append((C, t))
            assert cuts
            C, t = max(cuts, key=lambda ct: len(ct[0]))
            assert any(t in p for p in records[0])
            if t in T:
                counts["target bottleneck"] += 1
            else:
                continuations = paths(G, t, T, C)
                assert pair(continuations, continuations)
                counts["later fork"] += 1


def main():
    assert __debug__
    total = Counter()
    for n in range(2, 6):
        count = Counter()
        for G, V in graphs(n):
            count["connected graphs"] += 1
            tests(G, V, count)
        print(n, sorted(count.items()))
        total.update(count)
    print("total", sorted(total.items()))
    print("All checks passed")


if __name__ == "__main__":
    main()
