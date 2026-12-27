"""Enumerate small logical completions and weighted cycle sums. Python 3.10+."""
from collections import Counter
from itertools import combinations, combinations_with_replacement

from check_high_route import graph, reach, vertices

assert __debug__


def two_connected(G):
    V = (1 << len(G)) - 1
    for v in vertices(V):
        S = V ^ (1 << v)
        if reach(G, S, S & -S) != S:
            return False
    return True


def cuts(G, sites):
    V = (1 << len(G)) - 1
    for x, y in combinations(vertices(V), 2):
        S = V ^ (1 << x) ^ (1 << y)
        if reach(G, S, sites) != S:
            return False
    return True


def circuits(G):
    out = Counter()
    for x in range(len(G)):
        stack = [(x, 1 << x, -1)]
        while stack:
            last, seen, first = stack.pop()
            if first >= 0 and first < last and G[last] & (1 << x):
                out[seen.bit_count()] += 1
            for j in vertices(G[last] & ~seen):
                if j > x:
                    stack.append((j, seen | (1 << j), j if first < 0 else first))
    return out


def completion(n, stats):
    # v=0, p=1, q=2. Test exactly the connected-component condition
    # implied by the outside of a three-connected graph.
    E = list(combinations(range(n), 2))
    for mask in range(1 << len(E)):
        edges = [E[i] for i in vertices(mask)]
        B = [0] * n
        for a, b in edges:
            B[a] |= 1 << b
            B[b] |= 1 << a
        if B[0].bit_count() != 2 or not two_connected(B) or not cuts(B, 7):
            continue
        K = graph(n + 1, edges + [(i, n) for i in range(3)])
        assert K is not None
        stats["three-connected completions"] += 1
        K[0] ^= 1 << n
        K[n] ^= 1
        assert two_connected(K)
        assert K[n].bit_count() == K[0].bit_count() == 2
        # Count new cycles by all p,q paths inside B and compare with
        # independent direct simple-cycle enumeration of the opened body.
        expected = circuits(B)
        stack = [(1, 2)]
        while stack:
            i, S = stack.pop()
            if i == 2:
                expected[S.bit_count() + 1] += 1
                stats["opened p,q routes"] += 1
            else:
                for j in vertices(B[i] & ~S):
                    stack.append((j, S | (1 << j)))
        assert expected == circuits(K)
        stats["new dyadic created"] += int(any(
            not (L & (L - 1)) and count > circuits(B)[L]
            for L, count in expected.items()))


def prices(stats):
    # J=5, delta=1/4. First test all independent choices explicitly.
    opts = [(1,), (2,), (3,), (5,), (1, 2, 3, 4, 6),
            (2, 3, 4, 5, 6, 8), (4, 5, 6, 7, 8, 9, 10, 11, 12)]
    for q in range(3, 10):
        for seq in combinations_with_replacement(opts, q):
            totals = {0}
            lo = hi = 0
            for menu in seq:
                totals = {a + b for a in totals for b in menu}
                if menu[-1] > 5:
                    top = 11 if menu[-1] == 12 else menu[-2]
                    assert 4 * (top - 2 * menu[0]) >= menu[-1]
                    lo += menu[0]
                    hi += top
                else:
                    lo += menu[-1]
                    hi += menu[-1]
            assert set(range(lo, hi + 1)) <= totals
            if hi >= 2 * lo:
                assert any(not (L & (L - 1)) for L in totals)
                stats["excess test"] += 1
            if all(L & (L - 1) for L in totals):
                assert max(totals) <= 25 * q
                stats["avoiding combinations"] += 1
            stats["all price combinations"] += 1


if __name__ == "__main__":
    results = Counter()
    for n in (4, 5, 6):
        completion(n, results)
    prices(results)
    for key in sorted(results):
        print(key, results[key])
    print("PASS finite completion and length checks only")
