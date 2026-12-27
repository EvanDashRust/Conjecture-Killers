"""Independent small tests for weighted_carrier_cut.md (Python 3.10+)."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from random import Random

from check_high_route import boundary, cut, reach, subsets, vertices

assert __debug__


def graph(n, edges):
    G = [0] * n
    for a, b in edges:
        G[a] |= 1 << b
        G[b] |= 1 << a
    return G


def geometry(G, rng, stats):
    V = (1 << len(G)) - 1
    for v in vertices(V):
        S = V ^ (1 << v)
        if reach(G, S, S & -S) != S:
            return
    stats["2-connected graphs"] += 1
    w = {(a, b): rng.randint(1, 17) for a, b in combinations(vertices(V), 2)
         if G[a] & (1 << b)}
    circ = cost = 0
    for x in vertices(V):
        stack = [(x, 1 << x, 0)]
        while stack:
            a, seen, p = stack.pop()
            if seen.bit_count() >= 3 and G[a] & (1 << x):
                circ = max(circ, seen.bit_count())
                cost = max(cost, p + w[x, a])
            for b in vertices(G[a] & ~seen):
                if b > x:
                    stack.append((b, seen | (1 << b), p + w[min(a, b), max(a, b)]))

    @lru_cache(None)
    def links(x, target):
        out = []
        stack = [(x, 1 << x, 0)]
        while stack:
            a, used, p = stack.pop()
            if target & (1 << a):
                out.append((used, p))
                continue
            for b in vertices(G[a] & ~used):
                stack.append((b, used | (1 << b), p + w[min(a, b), max(a, b)]))
        return out

    for x, y in combinations(vertices(V), 2):
        opts = links(x, 1 << y)
        assert max(p for _, p in opts) * 2 >= circ
        assert min(p for _, p in opts) <= cost
        for T in subsets(V):
            if T.bit_count() < 2:
                continue
            assert any(not (U & W) and p + q <= 2 * cost
                       for U, p in links(x, T) for W, q in links(y, T))
            stats["pairs to target sets"] += 1
            if T.bit_count() == 2 and boundary(G, T & -T) & T:
                stats["pairs to prescribed edge"] += 1


def rank_trial(G, A, parts, stats):
    V = (1 << len(G)) - 1

    @lru_cache(None)
    def rank(Y):
        return cut(G, V, A, Y)

    d, X = max((Y.bit_count(), Y) for Y in subsets(V ^ A)
               if all((Y & S).bit_count() % 3 == 0 for S in parts)
               and rank(Y) == Y.bit_count())
    assert all(rank(X | S) <= d + 2 for S in parts)
    # Directly form the anchored enclosure used by the separator proof.
    R = 0
    for S in subsets(V ^ A):
        if (boundary(G, S) | (X & ~S)).bit_count() > d + 2:
            continue
        if reach(G, S, X) == S:
            R |= S
    T = X | boundary(G, R)
    assert T.bit_count() <= 6 * d
    assert all(cut(G, V ^ T, A & ~T, S & ~T) <= 2 for S in parts)
    stats["rank trials"] += 1
    stats["positive batch"] += int(bool(d))
    stats["nontrivial enlargement"] += int(bool(T & ~X))


def run():
    rng = Random(6431934)
    stats = Counter()
    for n in (5, 6, 7):
        E = tuple(combinations(range(n), 2))
        masks = (range(1 << len(E)) if n == 5 else
                 [rng.getrandbits(len(E)) for _ in range(110)])
        for mask in masks:
            geometry(graph(n, (E[i] for i in vertices(mask))), rng, stats)
    for n, A, parts in ((9, 7, (56, 448)), (10, 15, (112, 896)),
                        (11, 15, (240, 1792))):
        assert sum(parts) + A == (1 << n) - 1
        E = tuple(combinations(range(n), 2))
        for _ in range(180):
            p = rng.randrange(1, 8)
            G = graph(n, (e for e in E if rng.randrange(10) < p))
            rank_trial(G, A, parts, stats)
    assert stats["nontrivial enlargement"] > 0
    for key in sorted(stats):
        print(key, stats[key])
    print("PASS local geometry and separator checks only")


if __name__ == "__main__":
    run()
