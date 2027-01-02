"""Finite geometry controls for contact layers, metric repair and envelopes."""
from collections import Counter
from itertools import combinations
import random
import networkx as nx

rng = random.Random(8444)
C = Counter()


def edge(a, b):
    return (min(a, b), max(a, b))


def path_edges(seq):
    return {edge(a, b) for a, b in zip(seq, seq[1:])}


def host(n):
    G = nx.cycle_graph(n)
    for _ in range(n//2 + 1):
        G.add_edge(*rng.sample(range(n), 2))
    return G


def tree(G, terminals):
    # Coverage and cyclic costs are topological properties of pruned trees,
    # even before taking an optimum Steiner tree.
    needed = set(terminals)
    root = min(needed)
    T = nx.dfs_tree(G, root).to_undirected()
    changed = True
    while changed:
        changed = False
        for v in list(T):
            if v not in needed and T.degree(v) == 1:
                T.remove_node(v)
                changed = True
    assert needed <= set(T)
    return T


def layer():
    for _ in range(180):
        n = rng.randint(8, 26)
        G = host(n)
        m = rng.randrange(3, n-2)
        A = set(range(m))
        G.add_edge(m-1, 0)
        J = G.subgraph(A).copy()
        selected = []
        for U in nx.connected_components(G.subgraph(set(G) - A)):
            candidates = [(x, y) for x in U for y in G[x] if y in A]
            E = rng.sample(candidates, rng.randrange(1, 1 + len(candidates)))
            if len({y for x, y in E}) == 1:
                E.append(next(e for e in candidates if e[1] != E[0][1]))
            selected += E
            T = tree(G.subgraph(U), [x for x, y in E])
            J.add_edges_from(T.edges())
            J.add_edges_from(E)
            assert T.number_of_nodes() <= len(U)
            C["physical Steiner attachments"] += 1
        assert nx.is_biconnected(J)
        assert nx.is_biconnected(G.subgraph(J))
        assert all(J.has_edge(*e) for e in selected)
        C["prescribed attached edges"] += len(selected)


def incidence_graph(G, pieces, requested):
    owner = {v: i for i, part in enumerate(pieces) for v in part}
    aux = nx.Graph()
    aux.add_nodes_from(range(len(pieces)))
    link = {}
    for u, v in G.edges():
        a, b = owner[u], owner[v]
        if a == b:
            continue
        aux.add_edge(a, b)
        link.setdefault(edge(a, b), [edge(u, v)])
    assert nx.is_connected(aux)
    omitted = set(aux) - requested
    assert not aux.subgraph(omitted).number_of_edges()
    original = aux.copy()
    for w in omitted:
        for a, b in combinations(list(aux[w]), 2):
            aux.add_edge(a, b)
            link.setdefault(edge(a, b), link[edge(a, w)] + link[edge(w, b)])
        aux.remove_node(w)
    # Greedily delete redundant edges respecting all one-node deletions.
    def same_after(G, F, a):
        Q = set(G) - {a}
        return all(nx.is_connected(F.subgraph(block)) for block in
                   nx.connected_components(G.subgraph(Q)))
    H = aux.copy()
    for a, b in list(aux.edges()):
        H.remove_edge(a, b)
        if not nx.is_connected(H) or not all(same_after(aux, H, x) for x in aux):
            H.add_edge(a, b)
    assert H.number_of_edges() <= 2 * len(H)
    for a in requested:
        V = set(original) - {a}
        for T in nx.connected_components(original.subgraph(V)):
            small = requested & T
            if small:
                assert nx.is_connected(H.subgraph(small))
                C["connections after a deletion"] += 1
    return set(e for a, b in H.edges() for e in link[edge(a, b)])


def release(G, Y, all_components, indicators, original):
    # Original includes every requested end contact.
    Z = nx.Graph()
    Z.add_nodes_from(Y)
    Z.add_edges_from(original | indicators)
    for U in all_components:
        feet = set(U) & set(Z)
        if feet:
            T = tree(G.subgraph(U), feet)
            Z.add_edges_from(T.edges())
    return Z


def repairs():
    for _ in range(320):
        G = host(rng.randint(7, 22))
        Y = set(rng.sample(list(G), rng.randrange(1, len(G))))
        parts = [{u} for u in Y]
        targets = []
        outside = list(nx.connected_components(G.subgraph(set(G) - Y)))
        parts += outside
        requested = set(range(len(Y)))
        actual = set()
        chosen = []
        for i, U in enumerate(outside):
            d0, x, y = max(((nx.shortest_path_length(G.subgraph(U), x, y) -
                             nx.shortest_path_length(G, x, y), x, y)
                            for x, y in combinations(U, 2)), default=(0, min(U), min(U)))
            if d0 <= 0:
                continue
            requested.add(i + len(Y))
            path = nx.shortest_path(G, x, y)
            ext = {}
            for V in nx.connected_components(G.subgraph(set(G) - U)):
                for site in V:
                    ext[site] = min(V)
            p = 0
            fixed = set()
            while p < len(path)-1:
                if path[p+1] in U:
                    fixed.add(edge(path[p], path[p+1]))
                    p += 1
                    continue
                w = ext[path[p+1]]
                q = max(j for j in range(p+1, len(path)) if ext.get(path[j]) == w)
                assert path[q+1] in U
                actual.add(edge(path[p], path[p+1]))
                actual.add(edge(path[q], path[q+1]))
                targets.append((U, path[p], path[q+1]))
                p = q+1
            chosen.append((U, d0, x, y, fixed, len(path)-1))
        assert len(targets) <= len(Y) + len(outside) - 1
        indicators = incidence_graph(G, parts, requested)
        Z = release(G, Y, outside, indicators, actual)
        bridges = set(edge(a, b) for a, b in nx.bridges(Z))
        Z.remove_edges_from(bridges)
        for U, a, b in targets:
            assert nx.has_path(Z.subgraph(U), a, b)
            C["cyclic metric repairs"] += 1
        for U, d0, x, y, fixed, old in chosen:
            restored = Z.subgraph(U).copy()
            restored.add_edges_from(fixed)
            assert old + d0 <= nx.shortest_path_length(restored, x, y)
            assert nx.shortest_path_length(restored, x, y) <= old + Z.subgraph(U).number_of_edges()
            C["summed distortion tests"] += 1


def envelopes():
    for _ in range(230):
        G = host(rng.randint(12, 35))
        pieces = []
        cur = 0
        while cur + 3 <= len(G):
            n = min(rng.randint(2, 5), len(G) - cur)
            pieces.append(set(range(cur, cur+n)))
            cur += n + rng.randint(0, 3)
        Y = set.union(*pieces)
        outside = list(nx.connected_components(G.subgraph(set(G) - Y)))
        requested = set(range(len(pieces)))
        actual, routes = set(), []
        for U in pieces:
            S = G.subgraph(U)
            actual.update(edge(a, b) for a, b in S.edges())
            # Use selected ears via shortest paths avoiding individual seed sites.
            for v in U:
                W = set(G) - {v}
                for a, b in combinations(U - {v}, 2):
                    p = nx.shortest_path(G.subgraph(W), a, b)
                    visits = [j for j, x in enumerate(p) if x in U]
                    for i, j in zip(visits, visits[1:]):
                        if j > i+1:
                            routes.append((U, p[i:j+1]))
            if len(U) == 2:
                a, b = sorted(U)
                H = G.copy()
                H.remove_edge(a, b)
                routes.append((U, nx.shortest_path(H, a, b)))
        for U, p in routes:
            actual.update([edge(p[0], p[1]), edge(p[-2], p[-1])])
            for j, V in enumerate(outside):
                if p[1] in V or p[-2] in V:
                    requested.add(len(pieces)+j)
        indicators = incidence_graph(G, pieces+outside, requested)
        Z = release(G, Y, outside, indicators, actual)
        bridges = set(edge(a, b) for a, b in nx.bridges(Z))
        for U in pieces:
            H = G.subgraph(U).copy()
            for V, path in routes:
                if U != V:
                    continue
                p = nx.shortest_path(Z.subgraph(set(Z)-V), path[1], path[-2])
                q = [path[0], *p, path[-1]]
                assert nx.is_simple_path(G, q)
                assert not path_edges(q) & bridges
                nx.add_path(H, q)
                C["simultaneous envelope ears"] += 1
            assert nx.is_biconnected(H)
            C["2-connected seed enlargements"] += 1


def augmentations():
    for _ in range(320):
        G = host(rng.randint(6, 25))
        e, f = rng.sample(list(G.edges()), 2)
        P = min((nx.shortest_path(G, a, b) for a in e for b in f), key=len)
        A = set(e) | set(f) | set(P)
        def make_network(H):
            D = nx.DiGraph()
            for x in H:
                D.add_edge(2*x, 2*x+1, capacity=1)
                for y in H[x]:
                    D.add_edge(2*x+1, 2*y, capacity=3)
            for a in e:
                D.add_edge(-1, 2*a, capacity=3)
            for b in f:
                D.add_edge(2*b+1, -2, capacity=3)
            return D
        D = make_network(G)
        initial = [-1, *(w for v in P for w in (2*v, 2*v+1)), -2]
        for a, b in zip(initial, initial[1:]):
            D.add_edge(b, a, capacity=1)
            if D[a][b]["capacity"] == 1:
                D.remove_edge(a, b)
        path = nx.shortest_path(D, -1, -2)
        outside = list(nx.connected_components(G.subgraph(set(G) - A)))
        contacts = set()
        inside = lambda x: x >= 0 and x//2 in A
        for i, j in zip(path, path[1:]):
            if min(i, j) >= 0 and inside(i) != inside(j):
                contacts.add(edge(i//2, j//2))
        Z = release(G, A, outside, contacts, set())
        Z.add_edges_from(G.subgraph(A).edges())
        assert nx.maximum_flow_value(make_network(Z), -1, -2) >= 2
        assert any(e[0] in S and e[1] in S and f[0] in S and f[1] in S
                   for S in nx.biconnected_components(Z))
        C["augmented two-edge tests"] += 1


if __name__ == "__main__":
    layer()
    repairs()
    envelopes()
    augmentations()
    for name in sorted(C):
        print(name, C[name])
    print("All checks passed")
