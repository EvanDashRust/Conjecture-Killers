"""Checks of individual turns, physical return nets and sparse enclosures."""

from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


def edge(a, b):
    return tuple(sorted((a, b)))


def pairs(P):
    return [edge(x, y) for x, y in zip(P, P[1:])]


def fixture(G, C):
    cycles = sorted(nx.simple_cycles(G), key=lambda P: (len(P), P))
    cycles = [pairs(P + [P[0]]) for P in cycles if len(P) >= 3]
    edges = sorted(edge(x, y) for x, y in G.edges)
    witnesses = {}
    dist = {(e, e): 0 for e in edges}
    for circuit in cycles:
        for e, f in combinations(circuit, 2):
            if (e, f) not in dist:
                witnesses[e, f] = witnesses[f, e] = circuit
                dist[e, f] = dist[f, e] = len(circuit)
    assert len(dist) == len(edges)**2
    for y in G:
        M = G.copy()
        M.remove_node(y)
        N = sorted(G[y])
        F = {w: dict(nx.single_source_shortest_path_length(M, w)) for w in N}
        for x, z in combinations(N, 2):
            assert dist[edge(x, y), edge(y, z)] == 2 + F[x][z]
            C["turns"] += 1
        for t in range(1, 5):
            H = nx.Graph()
            H.add_nodes_from(N)
            H.add_edges_from((x, w) for x, w in combinations(N, 2) if F[x][w] <= t)
            if nx.is_connected(H):
                continue
            for part in nx.connected_components(H):
                mask = {edge(x, y) for x in part}
                assert any(len(mask.intersection(circuit)) % 2 for circuit in cycles)
                assert not any(len(mask.intersection(circuit)) % 2
                               for circuit in cycles if len(circuit) <= t+2)
                C["proper classes"] += 1
    for e in edges:
        for f in edges:
            assert all(dist[e, f] <= dist[e, w]+dist[w, f] for w in edges)
    old = []
    H = nx.Graph()
    for R in (8, 4, 2, 1):
        cur = old.copy()
        for e in edges:
            if not cur or min(dist[e, f] for f in cur) > R:
                cur.append(e)
        assert all(dist[e, f] > R for e, f in combinations(cur, 2))
        assert set(old) <= set(cur)
        if len(cur) > 1:
            for e in cur:
                if e in old:
                    continue
                q = min(old, key=lambda f: dist[e, f])
                assert dist[e, q] <= 2*R
                H.add_edges_from(witnesses[e, q])
                assert nx.is_biconnected(H)
                C["links"] += 1
        Y = {v for f in cur for v in f}
        for e in edges:
            if e in cur:
                continue
            q = min(cur, key=lambda f: dist[e, f])
            row = witnesses[e, q]
            assert len(row) <= R
            if set(e) <= Y:
                continue
            Q = nx.Graph()
            Q.add_edges_from(t for t in row if t != q)
            path = nx.shortest_path(Q, *q)
            i = pairs(path).index(e)
            a = max(j for j in range(i+1) if path[j] in Y)
            b = min(j for j in range(i+1, len(path)) if path[j] in Y)
            assert b-a <= R and e in pairs(path[a:b+1])
            assert not (Y & set(path[a+1:b]))
            assert path[a] != path[b]
            C["proper returns"] += 1
        old = cur
    C["atlas"] += 1


def atlas():
    C = Counter()
    for G in nx.graph_atlas_g():
        if 3 <= len(G) <= 6 and nx.is_biconnected(G):
            fixture(G, C)
    print("Actual cycles", C["atlas"], "hosts", C["turns"], "turns",
          C["proper classes"], "parity classes", C["links"], "net links",
          C["proper returns"], "proper returns")


def controls():
    # The close records use a long subdivided cycle of hubs. Disjoint
    # private spokes at each hub supply the nonclose records. No exclusion
    # hypothesis is needed for the truncation and first-hit assertions.
    G = nx.Graph()
    hubs = set(range(20))
    G.add_nodes_from(hubs)
    close, far = [], []
    for y in sorted(hubs):
        w = (y+1) % len(hubs)
        mid = [len(G)+i for i in range(4)]
        nx.add_path(G, [y]+mid+[w])
        close.extend([(y, mid[0]), (w, mid[-1])])
        interior = list(range(len(G), len(G)+112))
        nx.add_path(G, [y]+interior+[(y+10) % len(hubs)])
        for x in interior[::2]:
            G.add_edge(y, x)
        far.extend([(y, interior[4]), (y, interior[48])])
    occupied, count, projection = set(), 0, nx.DiGraph()
    for y in sorted(hubs):
        M = G.copy()
        M.remove_node(y)
        selected = [x for y1, x in close+far if y1 == y]
        for x, z in combinations(selected, 2):
            assert nx.shortest_path_length(M, x, z) > 15
        for y1, x in close:
            if y1 != y:
                continue
            d = nx.single_source_shortest_path_length(M, x)
            w = min(hubs-{y}, key=lambda u: d[u])
            assert d[w] <= 4 and not projection.has_edge(y, w)
            projection.add_edge(y, w)
        for y1, x in far:
            if y1 != y:
                continue
            d = nx.single_source_shortest_path_length(M, x)
            assert min(d[w] for w in hubs-{y}) > 16
            ball = {w for w, k in d.items() if k <= 7}
            assert not occupied.intersection(ball)
            occupied.update(ball)
            w = next(w for w in G[y] if 2 <= d[w] <= 3)
            Q = nx.shortest_path(M, x, w)
            assert set(Q) <= ball
            for A in (Q, list(reversed(Q))):
                assert len({y, *A}) == len(A)+1
                assert all(G.has_edge(a, b) for a, b in pairs([y]+A+[y]))
                count += 1
    assert nx.girth(projection.to_undirected()) == len(hubs)
    print("Separated controls", projection.number_of_edges(),
          "close records", len(far), "disjoint open balls", count, "closures")


def sampled_trees():
    rng, C = Random(976912), Counter()
    for _ in range(34):
        D = rng.randrange(3, 8)
        T = nx.path_graph(range(5*D + 1))
        for j in range(5):
            start = rng.randrange(len(T))
            fresh = range(len(T), len(T)+rng.randrange(2, 3*D))
            nx.add_path(T, [start] + list(fresh))
        routes = nx.single_source_shortest_path(T, 0)
        depth = {x: len(P)-1 for x, P in routes.items()}
        G = nx.Graph()
        G.add_node((0, 0))
        # A two-site part at each nonroot level, linked only to adjacent
        # parts. Each sampled upward arc can use either lane.
        for v in sorted(T):
            if not v:
                continue
            u = routes[v][-2]
            G.add_edge((v, 0), (v, 1))
            for x in range(2):
                for y in range(1 if not u else 2):
                    G.add_edge((v, x), (u, y))
        keep, paid = {0}, set()
        for v in T:
            if not v or depth[v] % D:
                continue
            end = next((x for x in T if depth[x] == depth[v]+D and v in routes[x]), None)
            if end is None:
                continue
            keep.add(v)
            row = set(routes[end][-D-1:-1])
            assert len(row) == D and not row.intersection(paid)
            paid.update(row)
            C["payments"] += 1
        S = {(0, 0)}
        for v in sorted(keep):
            if not v:
                continue
            P = routes[v][-D-1:]
            assert P[0] in keep
            S.update((x, 0) for x in P)
            S.add((P[D//2], 1))
        H = G.subgraph(S)
        assert nx.is_connected(H)
        assert max(min(depth[v]-depth[w] for w in routes[v] if w in keep)
                   for v in T) <= 2*D
        for U in nx.connected_components(G.subgraph(set(G)-S)):
            M = set(nx.node_boundary(G, U))
            Z = {x[0] for x in U}
            assert nx.diameter(T.subgraph(Z)) <= 8*D
            for v in M:
                inside = nx.single_source_shortest_path_length(H, v)
                assert max(inside[y] for y in M) <= 12*D
                C["labels"] += 1
            C["parts"] += 1
    print("Sampled levels", C["payments"], "disjoint bills", C["parts"],
          "open components", C["labels"], "external labels")


def returns():
    C = Counter()
    for i in range(54):
        X = nx.random_regular_graph(3, 20+2*(i % 9), seed=11*i+1)
        if not nx.is_biconnected(X):
            continue
        A = set(min(nx.cycle_basis(X), key=len))
        old = set()
        while len(A) < len(X):
            assert nx.is_biconnected(X.subgraph(A))
            P, witnesses = [], set()
            for U in nx.connected_components(X.subgraph(set(X)-A)):
                M = sorted(nx.node_boundary(X, U))
                assert len(M) >= 2
                tips = [y for y in M if len(A.intersection(X[y])) == 2
                        and set(X[y])-A <= U]
                assert tips and not set(tips).intersection(old)
                assert not set(tips).intersection(witnesses)
                witnesses.update(tips)
                for y in M:
                    x = min(U.intersection(X[y]))
                    w = M[0] if y != M[0] else M[1]
                    z = min(U.intersection(X[w]))
                    arc = nx.shortest_path(X.subgraph(U), x, z)
                    P.append([y]+arc+[w])
            old = A.copy()
            for row in P:
                j = next(j for j in range(1, len(row)) if row[j] in A)
                A.update(row[:j])
                assert row[1] in A
                if j > 1:
                    assert nx.is_biconnected(X.subgraph(A))
                    C["ears"] += 1
            assert all(set(X[y]) <= A for y in old)
            assert len(A) > len(old)
            C["private"] += len(witnesses)
            C["rounds"] += 1
    print("Contact restoration", C["rounds"], "rounds", C["ears"],
          "ears", C["private"], "private bivalents")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    atlas()
    controls()
    sampled_trees()
    returns()
