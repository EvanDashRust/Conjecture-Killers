"""Exact finite controls for radial_return.md. No numerical path estimates."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

import networkx as nx

stats = Counter()


def longest(J, x, y):
    return max(len(p) - 1 for p in nx.all_simple_paths(J, x, y))


def rooted(J, x, y):
    K = longest(J, x, y)
    assert x != y and nx.is_biconnected(J)
    P = {x: None, y: x}
    if J.order() > 2:
        R = J.subgraph(set(J) - {x}).copy()
        T = nx.Graph()
        for B in nx.biconnected_components(R):
            T.add_edges_from((frozenset(B), v) for v in B)
        assert nx.is_tree(T)
        T = nx.bfs_tree(T, y)
        spent = {y: 0}
        for B in nx.topological_sort(T):
            if not isinstance(B, frozenset):
                continue
            p, = T.predecessors(B)
            L = R.subgraph(B).copy()
            exits = [(longest(L, p, q), q) for q in B - {p}
                     if ({q} | nx.descendants(T, q)) & set(J[x])]
            r, q = min(exits)
            stats["multiple distinct exit prices"] += len(set(a for a, b in exits)) > 1
            for u in B - {p}:
                spent[u] = spent[p] + r
                assert spent[u] <= K - 1
            trial = rooted(L, p, q)
            assert trial.pop(p) is None
            assert set(P).isdisjoint(trial)
            P.update(trial)
    assert set(P) == set(J)
    assert {v for v in P if P[v] == x} == {y}
    assert P[x] is None
    for v in P:
        a, d, seen = v, -1, set()
        while a is not None:
            assert a not in seen
            seen.add(a)
            a, d = P[a], d + 1
        assert d <= K
        if d == K and K >= 3:
            stats["tight nontrivial heights"] += 1
    for u, v in J.edges():
        a, b = u, v
        while a is not None and a != v:
            a = P[a]
        while b is not None and b != u:
            b = P[b]
        assert a is not None or b is not None
    stats["rooted calls"] += 1
    return P


def crossing_data(G, S, Z):
    labels = sorted(set(nx.node_boundary(G, Z)))
    assert set(labels) <= set(S) and len(labels) >= 2
    prices = {}
    paths = []
    for x, y in combinations(labels, 2):
        routes = [p for p in nx.all_simple_paths(G.subgraph(Z | {x, y}), x, y)
                  if len(p) >= 3]
        prices[x, y] = max(len(p) - 1 for p in routes)
        paths.extend(routes)
        paths.extend([p[::-1] for p in routes])
    val, partition = min(
        (max(w for (x, y), w in prices.items() if (x in A) != (y in A)), A)
        for r in range(1, len(labels)) for A in combinations(labels, r))
    R = G.subgraph(Z).copy()
    R.add_edge(-1, -2)
    for a in labels:
        R.add_edges_from((-1 if a in partition else -2, v) for v in set(G[a]) & Z)
    assert longest(R, -1, -2) == val
    labelled = rooted(R, -1, -2)
    for k in range(2, max(prices.values()) + 1):
        F = nx.Graph()
        F.add_nodes_from(labels)
        F.add_edges_from(e for e in prices if prices[e] > k)
        assert nx.is_connected(F) == (val > k)
    stats["strict bipartition gain"] += val < max(prices.values())
    stats["folded bodies"] += 1
    return val, paths, {v: labelled[v] if labelled[v] in Z else None for v in Z}


def check_arms(G, S, K, critical):
    B, used, links = set(S), set(), {}
    while True:
        X = set()
        prev = {}
        chosen = None
        for Z in nx.connected_components(G.subgraph(set(G) - B)):
            if not (set(nx.node_boundary(G, Z)) & (S - used)):
                continue
            X.update(Z)
            val, routes, partial = crossing_data(G, B, Z)
            P = [p for p in routes if p[0] in S - used and len(p) > K + 1]
            if P:
                chosen = min(P, key=lambda p: (p[-1] in S, len(p), p))
                break
            assert val <= K
            prev.update(partial)
        if chosen is None:
            break
        p = chosen
        assert p[0] in S - used and p[-1] in B
        if p[-1] not in S:
            p = p + links[p[-1]][1:]
            stats["shared prefix completions"] += 1
        assert nx.is_simple_path(G, p)
        assert set(p[1:-1]).isdisjoint(S) and p[-1] in S and p[0] != p[-1]
        assert len(p) > K + 1 and set(p[1:K + 1]).isdisjoint(B)
        used.add(p[0])
        for i in range(1, K + 1):
            links[p[i]] = p[i::-1]
            B.add(p[i])
        stats["initial portions"] += 1
    assert len(B) == len(S) + K * len(used)
    assert set(prev) == X
    assert not set(nx.node_boundary(G, X | (S - used))) - B
    if critical:
        assert len(B | X) <= len(B) * 4 ** (K - 1)
        verify_weights(G, prev)


def weight(G, T):
    return sum((Fraction(len(set(G[v]) & T), G.degree(v) - min(3, G.degree(v)) + 1)
                for v in set(G) - T), start=Fraction())


def verify_weights(G, parent):
    kids = {v: [] for v in parent}
    kids[None] = []
    for v, p in parent.items():
        kids[p].append(v)

    def dfs(v):
        T, child = {v}, Fraction()
        for u in kids[v]:
            A, w = dfs(u)
            T.update(A)
            child += w
        w = weight(G, T)
        assert w >= 1 and child <= w + 3
        stats["exact subtree charges"] += 1
        return T, w

    assert sum(dfs(v)[1] for v in kids[None]) <= 3 * (G.order() - len(parent))


def local_critical(G):
    if sum(G.degree(v) < 3 for v in G) > 1:
        return False
    for r in range(1, len(G)):
        for T in combinations(G, r):
            if not any(len(set(G[v]) - set(T)) < min(G.degree(v), 3)
                       for v in set(G) - set(T)):
                return False
    return True


def inspect(G):
    critical = local_critical(G)
    stats["graphs"] += 1
    stats["deletion-critical fixtures"] += int(critical)
    for x, y in combinations(G, 2):
        rooted(G, x, y)
        stats["terminal pairs"] += 1
    S = set(min(nx.cycle_basis(G), key=lambda p: (len(p), p)))
    for K in [2, 3]:
        check_arms(G, S, K, critical)


if __name__ == "__main__":
    for H in nx.graph_atlas_g():
        if 3 <= len(H) <= 7 and nx.is_biconnected(H) and H.size() <= 11:
            inspect(H)
    for H in [nx.petersen_graph(), nx.circular_ladder_graph(5), nx.cubical_graph()]:
        inspect(H)
    # A connected body with a terminal reached via an earlier portion.
    F = nx.cycle_graph(5)
    for i in range(5):
        nx.add_path(F, [i, i + 5, i + 10, i + 15, 20])
    check_arms(F, set(range(5)), 3, False)
    print("2-connected atlas through 7 sites, 11 edges, plus synthetic fixtures")
    for key in sorted(stats):
        print(key, stats[key])
    print("All checks passed")
