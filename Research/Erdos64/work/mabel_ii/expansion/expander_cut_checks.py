"""Finite checks of contacts, projected paths, short trees and rail retention."""

from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


def removed(G, vertices):
    return nx.restricted_view(G, vertices, [])


def torso(K, s, t):
    eligible = {}
    for a, b in combinations(K, 2):
        if t in (a, b):
            continue
        for C in nx.connected_components(removed(K, [a, b])):
            if not (C & {s, t}):
                eligible[frozenset(C)] = (a, b)
    full = {C: p for C, p in eligible.items() if not any(C < U for U in eligible)}
    for C, U in combinations(full, 2):
        assert not C & U and not any(v in U for w in C for v in K[w])
    L = K.copy()
    for C, pair in full.items():
        L.remove_nodes_from(C)
        L.add_edge(*pair)
    return L, full


def core_test():
    rng, stat = Random(5081232), Counter()
    for K in nx.graph_atlas_g():
        if not 3 <= len(K) <= 6 or not nx.is_biconnected(K):
            continue
        choices = sorted((x, y) for x in K for y in K[x])
        if len(choices) > 5:
            choices = rng.sample(choices, 5)
        for s, t in choices:
            L, full = torso(K, s, t)
            P = max(len(p)-1 for p in nx.all_simple_paths(K, s, t))
            stat["folded cores"] += 1
            stat["removed regions"] += len(full)
            for C, (a, b) in full.items():
                H = removed(K, C)
                assert nx.has_path(H, a, b)
            for block in nx.biconnected_components(removed(K, {t})):
                if len(block) <= 2:
                    continue
                V = set(block) & set(L)
                for size in range(3):
                    for T in combinations(L, size):
                        W = V - set(T)
                        if W:
                            M = removed(L, T)
                            assert W <= nx.node_connected_component(M, min(W))
                            stat["residual tests"] += 1
                for a, b in combinations(sorted(V), 2):
                    for p in nx.all_simple_paths(K.subgraph(block), a, b):
                        seq = [x for x in p if x in L]
                        assert nx.is_simple_path(L, seq)
                        assert len(p)-1 <= 5*P
                        stat["priced paths"] += 1
            # Any endpoint removed from an ear that connects off J
            # to t belongs to a region crossing one of the two J ends.
            for path in list(nx.all_simple_paths(K, s, t))[:7]:
                if len(path) <= 3:
                    continue
                for a, b in combinations(range(1, len(path)-1), 2):
                    J = set(path[a:b+1])
                    unusual = []
                    for C in full:
                        for x in J & C:
                            if nx.has_path(removed(K, J-{x}), x, t):
                                assert path[a-1] in C or path[b+1] in C or (
                                    path[a] in C or path[b] in C)
                                unusual.append(C)
                                break
                    assert len(unusual) <= 2
                    stat["ends of intervals"] += 1
    print("Torso and true prices", dict(stat))


def path_list(G, labels):
    prices = {}
    for a, b in combinations(sorted(labels), 2):
        rows = [p for p in nx.all_simple_paths(G, a, b) if not set(p[1:-1]) & labels]
        assert rows
        prices[a, b] = [len(p)-1 for p in rows]
    return prices


def label_cores():
    rng, stat = Random(876131), Counter()
    for n in range(3, 10):
        for _ in range(35):
            Z = nx.random_labeled_tree(n, seed=rng)
            for i in range(2):
                x, y = rng.sample(range(n), 2)
                Z.add_edge(x, y)
            labels = set(range(n, n+rng.randrange(2, 6)))
            G = Z.copy()
            for t in labels:
                G.add_edges_from((t, x) for x in rng.sample(range(n), rng.randint(1, 2)))
            prices = path_list(G, labels)
            D = min(map(min, prices.values()))
            P = max(map(max, prices.values()))
            for _ in range(4):
                A = set(rng.sample(sorted(labels), rng.randint(1, len(labels)-1)))
                B = labels - A
                cap = max(max(row) for (x, y), row in prices.items() if (x in A) != (y in A))
                assert P <= 2*cap
                # Trim the first and last chain blocks by tree distance.
                tree = nx.Graph()
                for j, block in enumerate(nx.biconnected_components(G)):
                    tree.add_edges_from((x, -j-1) for x in block)
                _, path = min((len(p), p) for a in A for b in B
                              for p in [nx.shortest_path(tree, a, b)])
                assert not (set(path[1:-1]) & labels)
                for block in path[3:-2:2]:
                    assert not (set(tree[block]) & labels)
                stat["cut routes"] += 1
            for a, b in combinations(sorted(labels), 2):
                Q = nx.shortest_path(G, a, b)
                assert D <= len(Q)-1 <= P
                near = {x for x in labels if
                        10*min(nx.shortest_path_length(G, x, v) for v in Q) <= D}
                assert (len(near)-1)*4*D <= 5*P
                ordinary = set(Q) - labels
                far_neighbors = {u for t in labels-near for u in G[t]}
                # Use an arbitrary valid vertex cut. It may consume Q sites.
                T = {x for x in ordinary if x in far_neighbors}
                for C in nx.connected_components(removed(Z, T)):
                    if C & ordinary and C & far_neighbors:
                        T.update(C & far_neighbors)
                retained = set(near) | T
                for C in nx.connected_components(removed(Z, T)):
                    if C & ordinary:
                        retained.update(C)
                assert set(Q) <= retained
                assert all(set(G[v]) <= retained for v in retained-near-T)
                K = G.subgraph(retained)
                assert nx.shortest_path_length(K, a, b) == len(Q)-1
                stat["preserved geodesics"] += 1
                stat["intermediate labels"] += len(set(Q) & labels)-2
                stat["retained cut sites on Q"] += len(ordinary & T)
    print("Bounded cuts and far labels", dict(stat))


def star_groups():
    rng, stat = Random(39882991), Counter()
    for n in range(10, 85):
        for trial in range(7):
            if trial < 2:
                tree = nx.star_graph(n-1)
                root = 0
            else:
                tree = nx.random_labeled_tree(n, seed=rng)
                root = rng.randrange(n)
            J = nx.bfs_tree(tree, root)
            marks = set(rng.sample(sorted(J), rng.randrange(2, n)))
            depth = nx.single_source_shortest_path_length(J, root)
            r = 2 * max(depth.values())
            power = 1 << r.bit_length()
            used, roots = set(), set()
            while len(marks) >= 2:
                for w in sorted(J, key=lambda x: -depth[x]):
                    branch = nx.descendants(J, w) | {w}
                    positions = sorted(branch & marks)
                    if len(positions) >= 2:
                        break
                assert all(len((nx.descendants(J, x) | {x}) & marks) < 2 for x in J[w])
                if len(positions) < 8:
                    a, b = positions[:2]
                    row = nx.shortest_path(tree, a, b)
                    offset = len(row)-1
                    assert offset <= r
                    assert power+(power-offset)+offset == 2*power
                    assert not (set(row) & used)
                    used.update(row)
                    stat["binary joins"] += 1
                else:
                    roots.add(w)
                    for v in positions:
                        row = nx.shortest_path(tree, v, w)
                        offset = len(row)-1
                        assert offset <= r and power-offset+offset == power
                        assert not (set(row[:-1]) & used)
                        used.update(row[:-1])
                        stat["shared-root joins"] += 1
                    assert w not in used
                    used.add(w)
                marks -= branch
                J.remove_nodes_from(branch)
            assert roots <= used
            stat["trees"] += 1
    print("Power projections", dict(stat))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    core_test()
    label_cores()
    star_groups()
