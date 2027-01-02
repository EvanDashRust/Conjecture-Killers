"""Finite interfaces for radial_rail_cut.md and radial_incidence.md."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import random
import networkx as nx

rng = random.Random(79347)
counts = Counter()


def open_graph(n):
    G = nx.Graph()
    G.add_node(0)
    for i in range(1, n):
        G.add_edge(i, rng.randrange(i))
    for _ in range(rng.randrange(4)):
        G.add_edge(*rng.sample(range(n), 2))
    return G


def proper_max(G, U, L):
    res = 0
    for a, b in combinations(L, 2):
        test = G.subgraph(U | {a, b})
        for path in nx.all_simple_paths(test, a, b):
            if len(path) >= 3:
                assert set(path[1:-1]) <= U
                res = max(res, len(path) - 1)
                counts["proper passages tested"] += 1
    assert res
    return res


def depth_and_contact_prices():
    for _ in range(320):
        n = rng.randrange(4, 10)
        U = set(range(n))
        Z = open_graph(n)
        G = Z.copy()
        L = set(range(n, n + rng.randrange(2, 5)))
        for t in L:
            G.add_edges_from((t, u) for u in rng.sample(range(n), rng.randrange(1, 4)))
        x = min(L)
        root = rng.choice(list(G[x]))
        T = nx.dfs_tree(Z, root)
        P = proper_max(G, U, L)
        for t in L:
            for u in G[t]:
                d = nx.shortest_path_length(T, root, u)
                assert d <= 2 * P
                if x == t and d > 0:
                    counts["same label depth controls"] += 1
        for v in T:
            if v == root:
                continue
            W = nx.descendants(T, v) | {v}
            B = set(nx.node_boundary(Z, W))
            S = set(nx.node_boundary(G, W)) & L
            if not S:
                continue
            assert B and B <= nx.ancestors(T, v)
            assert not (W & (B | S))
            Q = proper_max(G, W, B | S)
            assert Q <= 4 * P
            counts["ancestor price caps"] += 1


def skeleton():
    for _ in range(150):
        n = rng.randrange(10, 36)
        G = open_graph(n)
        D = rng.randrange(10, 17)
        h = D // 6
        m = rng.randrange(3, 7)
        L = set(range(n, n + rng.randrange(8, 16)))
        cur = max(L) + 1
        for t in sorted(L):
            for u in rng.sample(range(n), rng.randrange(1, 4)):
                d = rng.randrange((D + 1) // 2, D)
                nx.add_path(G, [u, *range(cur, cur + d - 1), t])
                cur += d - 1
        Z = G.subgraph(set(G) - L)
        root = next(iter(G[min(L)]))
        T = nx.dfs_tree(Z, root)
        depths = nx.single_source_shortest_path_length(T, root)
        heads = [v for v in T if depths[v] % h == 0]
        owner = {}
        pieces = nx.DiGraph()
        members = {v: set() for v in heads}
        for u in T:
            p = next(iter(T.predecessors(u)), None)
            if depths[u] % h == 0:
                owner[u] = u
                pieces.add_node(u)
                if p is not None:
                    pieces.add_edge(owner[p], u)
            else:
                owner[u] = owner[p]
            members[owner[u]].add(u)
        active = {}
        contacts = {}
        for v in reversed(list(pieces)):
            contacts[v] = set(nx.node_boundary(G, members[v])) & L
            active[v] = contacts[v].copy()
            for w in pieces[v]:
                active[v].update(active[w])
        retained = {v for v in pieces if len(active[v]) >= m}
        assert root in retained
        leaves = {v for v in retained if not (set(pieces[v]) & retained)}
        skel = pieces.subgraph(retained)
        assert nx.is_tree(skel.to_undirected())
        J = 1 + max(depths[v] // h for v in retained)
        assert len(retained) <= J * len(leaves)
        for v in retained:
            near = set(nx.multi_source_dijkstra_path_length(
                G, members[v], cutoff=(D - 1) // 5)) & L
            assert len(near) <= 1
            counts["one near label"] += 1
        remote = Counter()
        used = set()
        seen = set()
        for v in retained:
            for w in set(pieces[v]) - retained:
                W = {w} | nx.descendants(T, w)
                B = set(nx.node_boundary(Z, W))
                assert not seen & W
                seen.update(W)
                assert B and B <= nx.ancestors(T, w)
                S = active[w]
                assert S == set(nx.node_boundary(G, W)) & L
                assert len(S) < m
                F = nx.Graph()
                F.add_edges_from((a, b) for a in W for b in G[a])
                for a in W:
                    assert set(F[a]) == set(G[a])
                d = nx.multi_source_dijkstra_path_length(F, B)
                for t in S:
                    if 5 * d[t] >= D:
                        remote[v] += 1
                        used.add(t)
                counts["open light subtrees"] += 1
        assert len(L - used) <= len(retained)
        for v in leaves:
            assert remote[v] >= m - 1 - len(nx.ancestors(pieces, v))
        counts["skeletons"] += 1


def low(G):
    return sum(d < 3 for _, d in G.degree())


def retention():
    for _ in range(360):
        n = rng.randrange(5, 13)
        U = set(range(n))
        Z = open_graph(n)
        F = Z.copy()
        L = set(range(n, n + rng.randrange(2, 5)))
        B = set(range(n + 5, n + 5 + rng.randrange(1, 5)))
        for t in L | B:
            F.add_edges_from((t, u) for u in rng.sample(range(n), rng.randrange(1, 3)))
        dist = nx.multi_source_dijkstra_path_length(F, B)
        remote = {t for t in L if dist[t] > 2}
        if not remote:
            continue
        paths = [nx.shortest_path(F, t, min(B, key=lambda b:
            nx.shortest_path_length(F, t, b))) for t in remote]
        tail = 2
        central = {v for p in paths for v in p[:-tail] if v in U}
        targets = set(nx.node_boundary(F, B))
        assert central.isdisjoint(targets)
        # Including endpoints is allowed. Add one source and sink.
        H = Z.copy()
        H.add_nodes_from([-1, -2])
        H.add_edges_from((-1, u) for u in central)
        H.add_edges_from((-2, v) for v in targets)
        cut = nx.minimum_node_cut(H, -1, -2)
        assert cut <= U
        kept = set(cut) | L
        for part in nx.connected_components(Z.subgraph(U - cut)):
            if part & central:
                assert not (part & targets)
                kept.update(part)
        for u in (U & kept) - cut:
            assert set(F[u]) <= kept
        for p in paths:
            assert set(p[:-tail]) <= kept
            kept.update(p[:-1])
        K = F.subgraph(kept)
        bound = sum(F.degree(u) < 3 for u in U) + len(cut) + len(L) * (tail + 1)
        assert low(K) <= bound
        covered = set()
        for C in nx.connected_components(K):
            group = C & remote
            if not group:
                continue
            p = next(p for p in paths if p[0] in C)
            assert set(p[:-1]) <= C
            b = p[-1]
            Q = K.subgraph(C).copy()
            Q.add_edge(p[-2], b)
            assert low(Q) <= bound + 1
            assert Q.degree(b) == 1
            for x, y in combinations(group | {b}, 2):
                for route in nx.all_simple_paths(Q, x, y):
                    assert not B & set(route[1:-1])
                    contacts = [j for j, u in enumerate(route) if u in L | B]
                    assert len(contacts) <= len(L) + 1
                    assert all(q - p >= 2 for p, q in zip(contacts, contacts[1:]))
                    counts["retained routes"] += 1
            assert not covered & group
            covered.update(group)
            counts["retained groups"] += 1
        assert covered == remote


def incidence_rank(G):
    return G.number_of_edges() - len(G) + nx.number_connected_components(G)


def identification():
    for _ in range(1500):
        n = rng.randrange(4, 45)
        F = nx.Graph()
        F.add_node(0, side=0)
        for i in range(1, n):
            p = rng.randrange(i)
            F.add_edge(p, i)
            F.nodes[i]["side"] = 1 - F.nodes[p]["side"]
        assert nx.is_tree(F)
        sites = [i for i in F if F.nodes[i]["side"] == 0]
        bins = [i for i in F if F.nodes[i]["side"] == 1]
        image = {i: n + rng.choice(bins) for i in bins}
        G = nx.Graph(nx.relabel_nodes(F, image))
        assert incidence_rank(G) <= len(bins) - len(set(image.values()))
        extra = rng.randrange(n)
        for _ in range(extra):
            G.add_edge(rng.choice(sites), image[rng.choice(bins)])
        r = incidence_rank(G)
        assert r <= len(bins) + extra
        deg = dict(G.degree())
        lam = sum(deg[x] == 1 for x in sites)
        q = nx.number_connected_components(G)
        a = sum(deg[v] - 2 for v in G if v not in sites)
        b = sum(max(0, deg[v] - 2) for v in sites)
        assert 2 * q + a + b == lam + 2 * r
        counts["rank under identifications"] += 1
    for _ in range(2000):
        eps = Fraction(rng.randrange(1, 100), 100)
        J = rng.randrange(3, 10**6)
        M = int(4 * J + 16 * J / eps) + 1
        lam, z = rng.randrange(10**6), rng.randrange(10**6)
        b = eps * z / 4
        s = Fraction(J, M - 4 * J) * (lam + 3 * b)
        assert 2 * s + b <= eps * lam + 2 * b <= eps * (lam + z)
        counts["coefficient bounds"] += 1


if __name__ == "__main__":
    depth_and_contact_prices()
    skeleton()
    retention()
    identification()
    for key in sorted(counts):
        print(key, counts[key])
    print("All checks passed")
