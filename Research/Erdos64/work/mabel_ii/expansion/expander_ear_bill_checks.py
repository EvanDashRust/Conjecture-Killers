"""Finite geometric fixtures for long first ears and inward-cone selections.

The examples check the combinatorial interfaces with modest sizes. They
do not purport to meet the asymptotic thresholds or the dyadic premise.
"""

from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


def add(G, x, y, cost):
    k = max(G, default=-1)+1
    P = [x] + list(range(k, k+cost-1)) + [y]
    nx.add_path(G, P)
    return P


def lengths(G, x):
    return nx.single_source_shortest_path_length(G, x)


def sources(G, A):
    # Split the labels by deleting their mutual edges and permitting no
    # transit at one. Every entry uses its true first and last edges.
    Z = G.subgraph(set(G)-A)
    rows = {}
    for x in sorted(A):
        H = G.subgraph(set(Z) | {x})
        pi = nx.single_source_shortest_path(H, x)
        for y in sorted(A-{x}):
            choices = [pi[z]+[y] for z in G[y] if z in Z and z in pi]
            if choices:
                rows[x, y] = min(choices, key=lambda P: (len(P), P))
    return rows


def first(G, A):
    Z = G.subgraph(set(G)-A)
    adj = {z: sorted(set(G[z]) & A) for z in Z}
    out = {}
    for x in sorted(A):
        H = G.subgraph(set(Z) | {x})
        d = lengths(H, x)
        q, y = min((d[u]+1, y) for u in Z if u in d
                   for y in adj[u] if y != x)
        last = min(u for u in G[y] if u in Z and d.get(u, -1) == q-1)
        out[x] = nx.shortest_path(H, x, last)+[y]
    return out


def near(G, P, Q, cap):
    # Distances from the sites of P to the list Q in G.
    if not Q:
        return None
    dist = nx.multi_source_dijkstra_path_length(G, set(Q), cutoff=cap, weight=None)
    hit = next((x for x in P if x in dist), None)
    if hit is None:
        return None
    path = [hit]
    while dist[path[-1]] > 0:
        path.append(min(x for x in G[path[-1]] if dist.get(x) == dist[path[-1]]-1))
    return path


def mixed_prefixes():
    stats = Counter()
    R = 1
    for seed in range(3):
        rng = Random(8632+seed)
        G = nx.Graph()
        A = set(range(9))
        G.add_nodes_from(A | {9, 10, 11})
        ebase = []
        # Some base sites are deliberately disconnected in the paid graph.
        for i in range(8):
            if rng.randrange(3):
                ebase.append((i, i+1))
        G.add_edges_from(ebase)
        for j, group in enumerate(([0, 1, 2, 3, 4], [5, 6], [7])):
            c = 9+j
            add(G, c, 8, 37+j)
            for x in group:
                add(G, x, c, rng.randrange(253, 415))
        E = first(G, A)
        del E[8]
        assert all(P[-1] == 8 for P in E.values())
        # Truncate each actual shortest ear by the largest residual choice.
        core = nx.MultiGraph()
        core.add_nodes_from(A)
        core.add_edges_from(ebase)
        Z = G.subgraph(set(G)-A)
        c0 = nx.number_connected_components(core)
        live = set(E)
        paid = []
        protected = []
        forced = 0
        while live:
            candidates = []
            for i in sorted(live):
                P = E[i]
                for j in sorted(live | {-1}):
                    if i == j:
                        continue
                    Q = set(core)-A if j == -1 else E[j][1:-1]
                    h = R if j == -1 else 10*R
                    T = near(Z, P[1:-1], Q, h)
                    if T is not None:
                        s = P.index(T[0])
                        candidates.append((len(P)-1-s, i, j, s, T))
            if not candidates:
                i = min(live)
                ids = {i}
                parts = [E[i]]
                row = E[i]
                stats["full"] += 1
            else:
                gap, i, j, s, T = max(candidates)
                ids = {i}
                parts = [E[i][:s+1]]
                row = E[i][:s] + T
                if j != -1:
                    u = E[j].index(T[-1])
                    parts.append(E[j][:u+1])
                    ids.add(j)
                    row += E[j][:u][::-1]
                    assert abs(gap-(len(E[j])-1-u)) <= len(T)-1
                    assert s+u+len(T)-1 >= max(len(E[i])-1, len(E[j])-1)
                    stats["pair"] += 1
                else:
                    stats["old"] += 1
            live.difference_update(ids)
            assert row[0] in core and row[-1] in core
            pre = nx.has_path(core, row[0], row[-1])
            e = [(x, y, core.add_edge(x, y)) for x, y in zip(row, row[1:])]
            if pre:
                paid.extend(e)
            else:
                forced += 1
            for P in parts:
                i = P[0]
                assert len(P)-1 >= (len(E[i])-1)/2-10*R
                kept = P[100*R:-100*R]
                assert kept
                protected.append(kept)
        assert forced <= c0-1
        bridges = {frozenset(e) for e in nx.bridges(core)}
        assert all(frozenset((x, y)) not in bridges for x, y, _ in paid)
        stats["cyclic"] += len(paid)
        for kept in protected:
            assert all(core.degree(x) == 2 for x in kept)
            stats["protected"] += len(kept)
        for P, Q in combinations(protected, 2):
            assert near(G, P, Q, R) is None
    print("Prefix walks", stats["pair"], "paired", stats["old"], "old",
          stats["full"], "full", stats["cyclic"], "cyclic steps",
          stats["protected"], "protected sites")


def guard(X, J, x, y, d):
    f, g = lengths(J, x), lengths(J, y)
    assert f[y] == d
    for u in J:
        if X.degree(u) != J.degree(u):
            assert max(f[u], g[u]) >= d-1


def cones():
    stats, rng = Counter(), Random(729445)
    d, M = 12, 52
    for _ in range(9):
        A = set(range(11))
        G = nx.path_graph(11)
        for i in range(10):
            add(G, i, 10, M+rng.randrange(3))
        for i in range(0, 8, 2):
            # Distinct pairs can be closer through the base than on the
            # selected proper approach.
            add(G, i, i+1, rng.randrange(M, 2*M-3))
        paths = sources(G, A)
        dist = {e: len(path)-1 for e, path in paths.items()}
        chosen = set(range(10))
        lam = M
        while chosen:
            used, selected = set(), []
            last = lam >= 2*M
            if not last:
                for i, j in combinations(sorted(chosen), 2):
                    if i in used or j in used or dist.get((i, j), float("inf")) > lam*17/16:
                        continue
                    assert dist[i, j] >= lam
                    selected.append(paths[i, j])
                    used.update((i, j))
            else:
                for i in sorted(chosen):
                    j = min(A-{i}, key=lambda y: dist.get((i, y), float("inf")))
                    selected.append(paths[i, j])
                    used.add(i)
            h = int(7*M/8 if last else 7*lam/16)
            assert h >= d
            old = set()
            for P in selected:
                for row in ([P] if last else [P, P[::-1]]):
                    x, y = row[0], row[h]
                    H = G.subgraph((set(G)-A) | {x})
                    f = lengths(H, x)
                    B = {w for w in H if f.get(w, 10**6) < h} | {y}
                    J = G.subgraph(B).copy()
                    assert not B.intersection(old)
                    old.update(B)
                    guard(G, J, x, y, h)
                    for Q in selected:
                        if P != Q:
                            assert not B.intersection(Q)
                    assert not B.intersection(row[h+1:])
                    stats["arms"] += 1
                    if nx.shortest_path_length(G, x, y) < h:
                        stats["short"] += 1
                    paid = set()
                    for p in range(0, h-d+1, d):
                        q = h-p if h-p < 2*d else d
                        v, w = row[p], row[p+q]
                        a, b = lengths(J, v), lengths(J, w)
                        sites = {z for z in J if max(a[z], b[z]) < q} | {v, w}
                        F = J.subgraph(sites)
                        W = nx.node_connected_component(F, v)
                        guard(G, J.subgraph(W), v, w, q)
                        assert d <= q <= 2*d
                        assert not paid.intersection(W-{v, w})
                        paid.update(W-{v, w})
                        stats["tiles"] += 1
            chosen.difference_update(used)
            lam *= 17/16
    print("Inward selection", stats["arms"], "arms", stats["tiles"],
          "guarded tiles", stats["short"], "ambient shortcuts")


def low_union():
    rng, C = Random(29291), Counter()
    for _ in range(32):
        G = nx.Graph()
        P = list(range(9))
        nx.add_path(G, P)
        Q = [0, 9, 10, 11, 12, 13, 14, 15, 16]
        for j in rng.sample(range(1, 8), rng.randrange(1, 5)):
            Q[j] = P[j]
        nx.add_path(G, Q)
        # Fold 8 and 16 only for the disjoint connection test.
        H = nx.relabel_nodes(G, {16: 8})
        H.add_edges_from([(-1, 0), (-1, 8)])
        V = set(H)-{-1, 0, 8}
        for x, y in combinations(sorted(V), 2):
            H.add_edges_from([(-2, x), (-2, y)])
            ps = list(nx.node_disjoint_paths(H, -2, -1))
            H.remove_node(-2)
            assert len(ps) == 2
            assert {p[-2] for p in ps} == {0, 8}
            assert {p[1] for p in ps} == {x, y}
            out = []
            for p in ps:
                q = p[1:-1]
                if q[-1] == 8 and not G.has_edge(q[-2], 8):
                    q[-1] = 16
                assert all(G.has_edge(a, b) for a, b in zip(q, q[1:]))
                out.append(q)
            assert set(out[0]).isdisjoint(out[1])
            assert sum(len(q)-1 for q in out) <= 16
            C["pairs"] += 1
    print("Real low-union pairs", C["pairs"], "unfolded two-ended approaches")


def histories():
    C = Counter()
    for count in range(3, 10):
        G = nx.path_graph(count+2)
        old = set(G)
        trunk = add(G, count, count+1, 83)
        A = set(old)
        rows = []
        for i in range(count):
            # All entered ears share an omitted tail, but in different histories.
            P = add(G, i, trunk[7], 34+i) + trunk[8:]
            A.update(P[:7])
            rows.append((P[5], old | set(P)))
        for i, (v, _) in enumerate(rows):
            add(G, v, rows[(i+1) % count][0], 110+i)
        H = G.subgraph(A)
        assert H.number_of_edges() < len(G)//4
        for v, base in rows:
            J = G.subgraph(set(G)-{v})
            dist = nx.multi_source_dijkstra_path_length(J, base-{v}, weight=None)
            for w in A-{v}:
                assert dist[w] <= 6
                C["access"] += 1
            for x in G[v]:
                if x not in A:
                    assert dist[x] >= 80
                    C["long"] += 1
    print("Branch histories", C["access"], "surviving accesses",
          C["long"], "long first edges")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    mixed_prefixes()
    cones()
    low_union()
    histories()
