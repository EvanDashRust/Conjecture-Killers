"""Topology tests for cut_path_bound.md and cut_order_bound.md.
Uses NetworkX 3.6+ for the standard finite graph atlas and traversal.
No assumption of dyadic avoidance is needed for these topology tests.
"""
from collections import Counter
from itertools import chain
from random import Random
import networkx as nx


def edge(u, v):
    return min(u, v), max(u, v)


def forest(G, A):
    F = G.subgraph(set(G)-A)
    T = nx.Graph()
    T.add_nodes_from(F)
    blocks = {}
    for j, sites in enumerate(nx.biconnected_components(F)):
        x = -1-j
        blocks[x] = sites
        T.add_edges_from((x, v) for v in sites)
    Q = T.copy()
    Q.add_nodes_from(A)
    Q.add_edges_from((u, v) for u, v in G.edges if u in A or v in A)
    assert nx.is_connected(Q)
    for x, y in nx.bridges(Q):
        assert any(v >= 0 and v not in A and Q.degree(v) == 1 for v in (x, y))
    return F, T, Q, blocks


def fill(Y, T):
    for C in nx.connected_components(T):
        sites = sorted(C & set(Y))
        if sites:
            for v in sites[1:]:
                nx.add_path(Y, nx.shortest_path(T, sites[0], v))


def add_attachments(Y, T, Q, A):
    # Connect A first and connect each remaining touched tree once.
    seen = {min(A)}
    while seen != A:
        u = min(A-seen)
        P = min((nx.shortest_path(Q, u, v) for v in seen), key=len)
        nx.add_path(Y, P)
        seen.update(A.intersection(P))
    fill(Y, T)
    for C in nx.connected_components(T):
        if C & set(Y) and not any(x in C and y in A or y in C and x in A
                                  for x, y in Y.edges):
            P = min((nx.shortest_path(Q, min(C & set(Y)), v) for v in A), key=len)
            nx.add_path(Y, P)
    fill(Y, T)
    assert nx.is_connected(Y)


def segments(Y, split, keep):
    seen = set()
    for x in sorted(split):
        for y in sorted(Y[x]):
            if edge(x, y) in seen or not keep(x, y):
                continue
            seq = [x, y]
            seen.add(edge(x, y))
            while seq[-1] not in split:
                z = seq[-1]
                assert Y.degree(z) == 2
                w, = set(Y[z])-{seq[-2]}
                assert keep(z, w)
                seen.add(edge(z, w))
                seq.append(w)
            yield seq
    assert seen == {edge(x, y) for x, y in Y.edges if keep(x, y)}


def complete_bridge_tests(Y, T, Q, A, ends, hist):
    original = {edge(x, y) for x, y in nx.bridges(Q)}
    partial = {edge(x, y) for x, y in nx.bridges(Y)}
    extra = partial-original
    split = A | ends | {v for v in Y if Y.degree[v] != 2 or A.intersection(Y[v])}
    chosen = set()
    for X in segments(Y, split, lambda x, y: True):
        left, right = [], []
        edges = list(zip(X, X[1:]))
        for i, (x, y) in enumerate(edges):
            if edge(x, y) not in extra:
                continue
            Q0 = Q.copy()
            Q0.remove_edge(x, y)
            path = nx.shortest_path(Q0, x, y)
            Y0 = Y.copy()
            Y0.remove_edge(x, y)
            side = nx.node_connected_component(Y0, x)
            idx = [j for j, v in enumerate(path) if v in Y]
            for l, r in zip(idx, idx[1:]):
                u, v = path[l], path[r]
                if u in side and v not in side:
                    assert u in A or v in A
                    route = tuple(path[l:r+1])
                    assert not (len(route) == 2 and Y.has_edge(u, v))
                    if u not in X[1:-1]:
                        left.append((i, route))
                    else:
                        assert v not in X[1:-1]
                        right.append((i, route))
                    break
            else:
                raise AssertionError((X, x, y))
        if left:
            chosen.add(max(left)[1])
        if right:
            chosen.add(min(right)[1])
    Z = Y.copy()
    for seq in chosen:
        nx.add_path(Z, seq)
    fill(Z, T)
    assert all(edge(x, y) in original for x, y in nx.bridges(Z))
    hist["extra"] += len(extra)
    hist["bypasses"] += len(chosen)
    return Z


def payment(G, A, F, Z, blocks, ends, hist):
    centers = {x for x in Z if x < 0}
    heavy = {x for x in centers if Z.degree[x] >= 3}
    assert all(Z.degree[x] >= 2 for x in centers)
    U = A | ends | {y for x in A | heavy for y in Z[x]}
    U.update(x for x in Z if x >= 0 and Z.degree[x] != 2)
    assert all(x >= 0 for x in U)
    K = nx.Graph()
    K.add_nodes_from(U)
    K.add_edges_from((x, y) for x, y in Z.edges if x in A or y in A)
    used = set()
    for x in heavy:
        H = G.subgraph(blocks[x])
        T = nx.bfs_tree(H, min(Z[x])).to_undirected()
        for y in Z[x]:
            nx.add_path(K, nx.shortest_path(T, min(Z[x]), y))
        hist["branching_centers"] += 1
    for X in segments(Z, U, lambda x, y: x not in A | heavy and y not in A | heavy):
        assert len(X) % 2
        assert all(z not in U for z in X[1:-1])
        sites = set().union(*(blocks[x] for x in X[1::2]))
        assert sites & set(K) == {X[0], X[-1]}
        assert sites & U == {X[0], X[-1]}
        if len(X) >= 7:
            comp = nx.node_connected_component(F.subgraph(set(F)-U), X[2])
            assert X[-3] in comp and not used.intersection(comp)
            used.update(comp)
            hist["middles"] += 1
        # Preserve edge identities by putting a unique formal token in series.
        nx.add_path(K, (X[0], X[1], X[-1]))
    for u, v in nx.bridges(K):
        if u < 0 or v < 0:
            b = min(u, v)
            comp = set(Z[b])
            assert any(i in U for i in comp)
            assert any(Z.degree[x] == 1 for x in comp)


def test_order(G, A, F, T, blocks, hist):
    heavy, roots = set(), set()
    for R in nx.connected_components(T):
        root = max(R)
        tree = nx.bfs_tree(T, root)
        for v in reversed(list(tree)):
            if v < 0:
                continue
            D = nx.descendants(tree, v) | {v}
            contacts = sum(len(A.intersection(G[w])) for w in D if w >= 0)
            if contacts >= 3:
                heavy.add(v)
                continue
            depth = Counter(nx.shortest_path_length(tree, v, i) for i in D if i < 0)
            assert max(depth.values(), default=0) <= 2
            for i in D:
                if i < 0:
                    assert sum(F.subgraph(blocks[i]).degree(w) < 3
                               for w in blocks[i]) <= 3
        for v in (set(R) - heavy):
            if v >= 0 and not any(a >= 0 and a not in heavy
                                  for a in nx.ancestors(tree, v)):
                roots.add(v)
    hist["first_light"] += len(roots)
    for C in nx.connected_components(F.subgraph(set(F)-heavy)):
        L = C & roots
        assert L and (len(L) == 1 or any(L <= R for R in blocks.values()))
        for D in nx.connected_components(F.subgraph(C-L)):
            assert len(set().union(*(set(F[v]) for v in D)) & L) == 1


def test(G, A, rng, hist):
    F, T, Q, blocks = forest(G, A)
    endpoints = set()
    unseen = set(F)
    while unseen:
        x = rng.choice(sorted(unseen))
        y = x
        unseen.remove(x)
        while (nexts := sorted(unseen.intersection(G[y]))) and rng.randrange(5):
            y = rng.choice(nexts)
            unseen.remove(y)
        endpoints.update((x, y))
        if not rng.randrange(3):
            break
    Y = nx.Graph()
    Y.add_nodes_from(A | endpoints)
    add_attachments(Y, T, Q, A)
    Z = complete_bridge_tests(Y, T, Q, A, endpoints, hist)
    payment(G, A, F, Z, blocks, endpoints, hist)
    if all(G.degree(x) >= 3 for x in F):
        test_order(G, A, F, T, blocks, hist)
    hist["examples"] += 1


def main():
    rng = Random(729)
    hist = Counter()
    for G in nx.graph_atlas_g():
        if len(G) < 3 or not nx.is_biconnected(G):
            continue
        for a in [1, len(G)//2]:
            test(G, set(rng.sample(list(G), a)), rng, hist)
        test(G, {x for x in G if G.degree(x) < 3} | {0}, rng, hist)
    for n in range(8, 45):
        G = nx.cycle_graph(n)
        test(G, {0}, rng, hist)
        test(G, {0, 1, 3}, rng, hist)
        for i in range(10):
            G = nx.cycle_graph(n)
            for _ in range(rng.randrange(n//2, 2*n)):
                G.add_edge(*rng.sample(range(n), 2))
            test(G, set(rng.sample(range(n), rng.randint(1, n//2))), rng, hist)
            test(G, {x for x in G if G.degree(x) < 3} | {0}, rng, hist)
    print("NetworkX", nx.__version__)
    for k, v in sorted(hist.items()):
        print(k, v)


if __name__ == "__main__":
    main()
