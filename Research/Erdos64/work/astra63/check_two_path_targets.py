"""Finite checks for two_path_targets.md, Python 3.10+, assertions required."""
from collections import Counter
from itertools import combinations
from random import Random

from check_high_route import boundary, graph, reach, vertices

assert __debug__


def link_masks(G, v, W, T):
    # All vertex sets of links reaching their first target through W.
    pending = [(v, 1 << v)]
    while pending:
        i, used = pending.pop()
        if T & (1 << i):
            yield used
        else:
            for j in vertices(G[i] & W & ~used):
                pending.append((j, used | (1 << j)))


def matching(G, starts, W, T):
    if not starts:
        return True
    for mask in link_masks(G, starts[0], W, T):
        if any(mask & (1 << i) for i in starts[1:]):
            continue
        if matching(G, starts[1:], W & ~mask, T & ~mask):
            return True
    return False


def hanging(G, W, stats):
    contacts = boundary(G, W)
    if contacts.bit_count() < 3 or reach(G, W, W & -W) != W:
        return
    for x in vertices(contacts):
        for triple in combinations(vertices(W | (1 << x)), 3):
            T = sum(1 << i for i in triple)
            assert any(matching(G, (x, y, z), W, T)
                       for y, z in combinations(vertices(contacts ^ (1 << x)), 2))
            stats["joint included in target triple" if x in triple
                  else "joint outside target triple"] += 1


def slot(G, stats):
    # Poles 0,1. A closed side with one connected open component.
    W = ((1 << len(G)) - 1) ^ 3
    if reach(G, W, 4) != W:
        return
    paths = list(link_masks(G, 0, W | 2, 2))
    union = 0
    for p in paths:
        union |= p
    if (union & W) != W:
        return
    stats["traversable connected open sides"] += 1
    for u, v in combinations(vertices(W), 2):
        T = (1 << u) | (1 << v)
        assert matching(G, (0, 1), W, T)
        stats["two pole links"] += 1
        for w in vertices(W):
            assert any(matching(G, (w, j), W, T) for j in (0, 1))
            stats["pole and interior links"] += 1

    # All possible winners, including those made maximal by slot weights.
    L = max(p.bit_count() - 1 for p in paths)
    for p in paths:
        inside = p & W
        if not inside:
            stats["direct winner allowed"] += 1
            continue
        seen = inside
        d = 0
        while seen != W:
            seen |= boundary(G, seen) & W
            d += 1
            assert d <= 2 * L
        stats["traversal access tests"] += 1
        stats["max logical distance"] = max(d, stats["max logical distance"])


def run():
    stats = Counter()
    n = 6
    E = tuple(combinations(range(n), 2))
    for mask in range(1 << len(E)):
        edges = [E[i] for i in vertices(mask)]
        G = graph(n, edges)
        if G:
            hanging(G, 7, stats)
        S = [0] * n
        for a, b in edges:
            S[a] |= 1 << b
            S[b] |= 1 << a
        slot(S, stats)
    rng = Random(64171321)
    for n in (8, 9, 10):
        seen = 0
        while seen < 60:
            G = graph(n, (e for e in combinations(range(n), 2)
                          if rng.randrange(n) < 4))
            if G:
                hanging(G, (1 << (n - 4)) - 1, stats)
                slot(G, stats)
                seen += 1
    for k in sorted(stats):
        print(k, stats[k])
    print("PASS finite linking and traversal claims only")


if __name__ == "__main__":
    run()
