"""Finite metric and disjointness checks, independent of the price theorems.

Run python -B expander_private_turns_check.py. The open sites in synthetic
examples stand for private traversals. No dyadic property is asserted.
"""
from random import Random

import networkx as nx


def off(X, S):
    return X.subgraph(set(X) - set(S))


def failures(R):
    """Private failed single site, failed outward path, nonprivate exit."""
    X = nx.cycle_graph(24)
    cases = []
    for i in range(12):
        x, y = 2*i, 2*i+1
        u, v, a, b, c = [(i, j) for j in range(5)]
        long = [(i, 10+j) for j in range(R+4)]
        P = [x, u, v, a]
        nx.add_path(X, P + [c, b])
        if i % 4 in (0, 1):
            X.add_edge(u, y)
            nx.add_path(X, [b] + long + [x])
            loss = v if i % 4 == 0 else a
            p = a if loss == v else c
            Y = {loss}
            q = u if loss == v else v
        elif i % 4 == 2:
            X.add_edge(b, x)
            nx.add_path(X, [u] + long + [y])
            Y, p, q = set(P) | {c}, long[0], y
        else:
            nx.add_path(X, [b] + long + [y])
            Y, p, q = set(P) | {c}, b, y
        cases.append((P, b, c, p, q, Y))
    assert nx.is_biconnected(X)
    T = set(range(24)).union(*(set(P) for P, *_ in cases))
    occupied = set()
    for i, (P, b, c, p, q, Y) in enumerate(cases):
        x, u, v, a = P
        W = nx.node_connected_component(off(X, T), c)
        private = set(nx.node_boundary(X, W)) <= set(P)
        assert private == (i % 4 != 3)
        assert set(X[c]) == {a, b}
        if private:
            D = W | set(P)
            J = {z for z in P if set(X[z])-D}
            assert J == {x, u}

            def available(lost):
                G = off(X, {lost, c})
                lengths = nx.multi_source_dijkstra_path_length(
                    G, {a, b}-{lost}, weight=None)
                return min(lengths.get(y, float('inf')) for y in J-{lost})

            assert all(available(w) < float('inf') for w in P)
            if i % 4 == 2:
                assert max(map(available, P)) <= R
                G = off(X, Y-{u})
                d = nx.single_source_shortest_path_length(G, u)
                assert min(d[z] for z in d.keys() & (T-set(P))) > R
            else:
                assert available(next(iter(Y))) > R
        else:
            d = nx.single_source_shortest_path_length(off(X, Y), b)
            assert min(d[z] for z in d.keys() & (T-set(P))) > R
        assert nx.is_connected(X.subgraph(Y))
        assert set(X[p]) & Y and set(X[q]) & Y
        G = off(X, Y)
        assert nx.shortest_path_length(G, p, q) >= R-1
        H = Y | set(nx.single_source_shortest_path_length(G, p, R//10))
        assert not (H & occupied)
        occupied |= H
    return len(cases)


def trimming():
    rng = Random(9304)
    count = removed = 0
    D = 10
    n = 25*D
    for _ in range(90):
        X = nx.path_graph(n)
        for j in range(n-3):
            if rng.randrange(4) == 0:
                X.add_edge(j, j+2)
        X.add_edges_from((n, j) for j in range(n))
        Z = {n, 1, 4}
        proposed = Z | set(rng.sample(range(2, n), 7))
        dist = nx.single_source_shortest_path_length(off(X, {n}), 0)
        kept = Z.copy()
        for part in nx.connected_components(X.subgraph(proposed-Z)):
            if min(dist[z] for z in part) <= 6*D:
                kept.update(part)
        assert nx.is_connected(X.subgraph(kept))
        assert max(dist[z] for z in kept-{n}) <= 8*D
        removed += len(proposed-kept)
        G, H = off(X, proposed), off(X, kept)
        for x in G:
            if dist[x] <= 2*D:
                assert nx.single_source_shortest_path_length(G, x, D) == (
                    nx.single_source_shortest_path_length(H, x, D))
                count += 1
    return count, removed


def charged_components():
    rng = Random(9419)
    tested = kept = hits = sharp = 0
    for X in nx.graph_atlas_g():
        if len(X) <= 1 or not nx.is_connected(X):
            continue
        H = [{v} for v in X]
        for trial in range(4):
            if len(H) == 1:
                break
            if trial:
                i = rng.randrange(len(H))
                candidates = [j for j, group in enumerate(H) if j != i
                              and set(nx.node_boundary(X, H[i])) & group]
                if candidates and rng.randrange(2):
                    H[i].update(H.pop(rng.choice(candidates)))
                else:
                    H.pop(i)
            saved = []
            lost = 0
            for i, root in enumerate(H):
                other = set().union(*(group for j, group in enumerate(H)
                                      if i != j))
                taken = set()
                for comp in nx.connected_components(off(X, root)):
                    W = set(comp)
                    extra = set(nx.node_boundary(X, W))-taken
                    if extra and rng.randrange(2):
                        v = min(extra)
                        if set(X[v]) <= root | W and set(X)-(W|{v}):
                            W.add(v)
                            taken.add(v)
                    assert set(nx.node_boundary(X, W)) <= root
                    if other & W:
                        lost += 1
                    else:
                        assert all(W.isdisjoint(U) for U in saved)
                        saved.append(W)
            tested += 1
            hits += lost
            kept += len(saved)
            assert lost <= 2*len(H)-2
            sharp += (lost == 2*len(H)-2 and len(H) > 1)
    return tested, hits, kept, sharp


if __name__ == '__main__':
    print('localized failures', sum(failures(R) for R in (12, 25, 60, 140)))
    print('distance balls, trimmed sites', *trimming())
    print('bag systems, hits, retained, sharp', *charged_components())
