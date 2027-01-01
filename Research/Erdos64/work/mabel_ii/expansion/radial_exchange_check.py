"""Exact physical controls for the relative gap parity lemma."""
from collections import Counter
from itertools import combinations
from pathlib import Path

import networkx as nx


def closure(path):
    return set(tuple(sorted(e)) for e in zip(path, path[1:]))


def exchange(P, Q):
    i = 0
    while P[i + 1] == Q[i + 1]:
        i += 1
    j = 1
    while P[-1 - j] == Q[-1 - j]:
        j += 1
    U = P[i:len(P) - j + 1]
    V = Q[i:len(Q) - j + 1]
    if set(U[1:-1]).isdisjoint(V[1:-1]):
        return len(U) + len(V) - 2, U, V, P[:i], P[len(P) - j + 1:]


def crossing(paths, a):
    for P in paths:
        if len(P) - 1 <= a:
            for Q in paths:
                if len(Q) - 1 > a:
                    entry = exchange(P, Q)
                    if entry:
                        yield entry


def parity(E, marked):
    return len(E & marked) % 2


def basis_threshold(G, cycles):
    idx = {tuple(sorted(e)): i for i, e in enumerate(G.edges())}
    rows = {}
    for E in sorted(cycles, key=len):
        b = sum(1 << idx[e] for e in E)
        while b:
            j = b.bit_length()
            if j in rows:
                b ^= rows[j]
            else:
                rows[j] = b
                break
        if len(rows) == G.size() - G.order() + 1:
            return len(E)
    raise AssertionError("cycle rank")


def inspect(G, terminals=None):
    cycles = [closure(p + p[:1]) for p in nx.simple_cycles(G)]
    stats["graphs"] += 1
    for s, t in terminals or combinations(G, 2):
        paths = list(nx.all_simple_paths(G, s, t))
        prices = sorted({len(p) - 1 for p in paths})
        for a, b in zip(prices, prices[1:]):
            g = b - a
            if g == 1:
                continue
            stats["gaps"] += 1
            ex = list(crossing(paths, a))
            minimum = min(h[0] for h in ex)
            assert g + 2 <= minimum <= a + b
            for M, U, V, P, S in ex:
                if M != minimum:
                    continue
                stats["minimum exchanges"] += 1
                C = closure(U) | closure(V)
                assert len(C) == M and C in cycles
                avail = {}
                for i in range(len(P) + 1):
                    for j in range(len(S) + 1):
                        prefix = P[:i]
                        suffix = S[len(S) - j:]
                        F = set(prefix + suffix)
                        A = a - i - j
                        threshold = max((M + g + 1) // 2, M - A)
                        X = set()
                        for q in paths:
                            if (len(q) - 1 <= a and q[:i] == prefix and
                                    q[len(q) - j:] == suffix and
                                    q[i] == (P + U)[i] and q[-1-j] == (V + S)[-1-j]):
                                X.update(closure(q[i:len(q) - j]))
                        avail[i, j] = X
                        assert closure(U) <= X
                        if i:
                            assert (X & C) <= avail[i - 1, j]
                        if j:
                            assert (X & C) <= avail[i, j - 1]
                        small = [E for E in cycles if len(E) <= threshold and
                                 all(F.isdisjoint(edge) for edge in E)]
                        assert all(E <= X or E.isdisjoint(X) for E in small)
                        stats["stages"] += 1
                        if C - X:
                            stats["mixed stages"] += 1
                            marks = []
                            for v in set(U + V):
                                marked = {e for e in X if v in e}
                                if parity(C, marked):
                                    assert all(not parity(E, marked) for E in small)
                                    marks.append(v)
                            assert len(marks) >= 2
                        if i == len(P) and j == len(S):
                            assert C - X
                            ell, L = len(U) - 1, len(V) - 1
                            m = (A - ell) // 2
                            sites = set(V[m+1:L-m])
                            assert len(sites) >= g + ell - 1
                            assert all(sites.isdisjoint(e) for e in X)
                            assert len(closure(V) - X) >= g + ell
                            R = G.subgraph(set(G) - F)
                            circ = U + V[-2:0:-1]
                            for pos, x in enumerate(circ):
                                dist = nx.single_source_shortest_path_length(R, x)
                                for n, y in enumerate(circ):
                                    d = abs(n - pos)
                                    assert dist[y] == min(d, M - d)
                            stats["central sites"] += len(sites)


def fixture(k, scale):
    G = nx.Graph()
    G.add_nodes_from(range(5))
    for a, b, price in [(0, 1, 1), (0, 3, 1), (2, 1, 1), (4, 1, 1),
                        (2, 3, k), (3, 4, k), (0, 2, k + 1), (0, 4, k + 1)]:
        nx.add_path(G, [a, *range(len(G), len(G) + scale * price - 1), b])
    assert nx.is_biconnected(G)
    assert {len(p) - 1 for p in nx.all_simple_paths(G, 0, 1)} == {
        scale * i for i in [1, k + 2, 3 * k + 2]}
    cycles = [closure(p + p[:1]) for p in nx.simple_cycles(G)]
    assert basis_threshold(G, cycles) == (k + 3) * scale < 2 * k * scale + 2
    if scale == 3:
        assert all(len(E) % 3 == 0 for E in cycles)
    inspect(G, [(0, 1)])
    stats["whole-graph counterexamples"] += 1


if __name__ == "__main__":
    stats = Counter()
    for G in nx.graph_atlas_g():
        if 3 <= len(G) <= 7 and G.size() <= 12 and nx.is_biconnected(G):
            inspect(G)
    for k in [3, 4, 6, 9, 13]:
        for scale in [1, 3]:
            fixture(k, scale)
    assert Path(__file__).with_suffix(".py").is_file()
    print("2-connected graph atlas through 7 sites and 12 edges, nonunit gaps")
    print("Plus explicit terminal fixtures k=3,4,6,9,13 at unit and triple scale")
    for key in sorted(stats):
        print(key, stats[key])
    print("All checks passed")
