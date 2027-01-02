"""Finite controls for terminal class turns and binary cycle covers."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import random

import networkx as nx

rng = random.Random(844503)
checks = Counter()


def central_classes():
    for _ in range(230):
        n = rng.randrange(4, 13)
        G = nx.path_graph(n)
        for _ in range(3):
            G.add_edge(*rng.sample(range(n), 2))
        groups = {}
        next_id = n
        for s in range(rng.randrange(2, 8)):
            groups[s] = []
            for a in rng.sample(range(n), rng.randrange(1, 4)):
                d = rng.randrange(3, 7)
                terminal = next_id + d - 1
                nx.add_path(G, [a, *range(next_id, terminal + 1)])
                groups[s].append(terminal)
                next_id = terminal + 1
        L = {v for g in groups.values() for v in g}
        U = set(G) - L
        H = G.subgraph(U)
        fields = {x: nx.single_source_shortest_path_length(G, x) for x in L}
        metric = nx.Graph()
        for x, y in combinations(groups, 2):
            d, a, b = min((fields[u][v], u, v) for u in groups[x] for v in groups[y])
            p = nx.shortest_path(G, a, b)
            assert set(p[1:-1]) <= U
            metric.add_edge(x, y, weight=d, path=p)
        tree = nx.minimum_spanning_tree(metric)
        central = []
        for x, y, data in tree.edges(data=True):
            p = data["path"]
            assert len(p) >= 5
            mid = p[2:-2]
            for v in mid:
                assert min(fields[u][v] for u in L) >= 2
                checks["central prices"] += 1
            central.append((mid, p))
        labels = set(nx.node_boundary(G, L))
        # Replace each edge-specific cut by a valid easy cut of its initial set.
        cut = set()
        for mid, p in central:
            opened = H.copy()
            opened.add_edges_from((-1, u) for u in mid)
            opened.add_edges_from((-2, v) for v in labels)
            cut.update(nx.minimum_node_cut(opened, -1, -2))
        middle = {v for mid, _ in central for v in mid}
        kept = set(cut)
        for W in nx.connected_components(H.subgraph(U - cut)):
            if W & middle:
                assert not (W & labels)
                kept.update(W)
        parts = list(nx.connected_components(H.subgraph(kept)))
        index = {v: i for i, W in enumerate(parts) for v in W}
        registration = nx.Graph()
        label = {v: j for j, g in groups.items() for v in g}
        stored = {}
        for mid, p in central:
            i = index[mid[0]]
            assert set(mid) <= parts[i]
            for q in (p, p[::-1]):
                j = label[q[0]]
                pos = next(r for r, a in enumerate(q) if a in parts[i])
                tail = q[:pos+1]
                assert pos <= 2 and set(tail[:-1]).isdisjoint(parts[i])
                registration.add_edge(j, ("C", i))
                stored[i, j] = tail
                checks["first-hit registrations"] += 1
        assert nx.is_connected(registration)
        root = 0
        removed = registration.copy()
        removed.remove_node(root)
        used = set()
        for connected in nx.connected_components(removed):
            joint = next(v for v in registration[root] if v in connected)
            E = removed.subgraph(connected).copy()
            E.add_edge(root, joint)
            active = [v for v in E if isinstance(v, int)]
            support = set()
            for u, v in combinations(active, 2):
                passage = nx.shortest_path(E, u, v)
                assert len(passage) % 2 == 1
                for a, node, b in zip(passage[::2], passage[1::2], passage[2::2]):
                    i = node[1]
                    P, Q = stored[i, a], stored[i, b]
                    assert not set(P) & set(Q)
                    H_i = G.subgraph(parts[i])
                    route = P[:-1] + nx.shortest_path(H_i, P[-1], Q[-1]) + Q[-2::-1]
                    assert nx.is_simple_path(G, route)
                    support.update(parts[i])
                    checks["physical class-to-class transits"] += 1
            assert support.isdisjoint(used)
            used.update(support)
            checks["root-split groups"] += 1


def edge(u, v):
    return tuple(sorted((u, v)))


def cycle_edges(C):
    return {edge(u, v) for u, v in zip(C, C[1:] + C[:1])}


def even_sets(G):
    all_sets = [set()]
    for c in nx.cycle_basis(G):
        a = cycle_edges(c)
        all_sets += [x ^ a for x in all_sets]
    return all_sets


def split_cycles(f):
    W = nx.Graph()
    W.add_edges_from(f)
    while W.number_of_edges() > 0:
        selected = nx.find_cycle(W)
        cycle = {edge(a, b) for a, b in selected}
        W.remove_edges_from(selected)
        assert len(cycle) >= 3
        yield cycle


def layers():
    for _ in range(220):
        n = rng.randrange(3, 8)
        J = nx.path_graph(n)
        for _ in range(5):
            J.add_edge(*rng.sample(range(n), 2))
        if not nx.cycle_basis(J):
            continue
        G = nx.Graph()
        for u in J:
            nx.add_path(G, [3*u, 3*u+1, 3*u+2])
        owner = {}
        for u, v in J.edges():
            hits = rng.sample(range(9), 1 + (rng.random() < .2))
            for q in hits:
                e = edge(3*u + q//3, 3*v + q%3)
                owner[e] = edge(u, v)
                G.add_edge(*e)
        active = {edge(a, b) for a, b in J.edges()} - {edge(a, b) for a, b in nx.bridges(J)}
        def project(E):
            res = set()
            for e in E:
                if e in owner:
                    res ^= {owner[e]}
            return frozenset(res)
        preimages = {project(E): E for E in even_sets(G)}
        assert set(preimages) == set(map(frozenset, even_sets(J)))
        V = list(preimages)
        a, b, c = next((a, b, c) for a in V for b in V for c in V if a | b | c == active)
        physical = [preimages[a], preimages[b], preimages[c]]
        loads, demands = Counter(), Counter()
        prices = {edge(a, b): rng.randint(0, 20) for a, b in G.edges()}
        selected = {}
        for mask in range(1, 8):
            S = set()
            for i, W in enumerate(physical):
                if mask & (1 << i):
                    S ^= W
            selected[mask] = S
            demands.update(project(S))
            loads.update(S)
            covered = set()
            for cycle in split_cycles(S):
                z = project(cycle)
                if z:
                    assert len(z) >= 3
                    assert len(set(cycle) & set(owner)) >= 3
                    covered.update(z)
                    checks["true cycles with three or more designations"] += 1
            assert project(S) <= covered
        assert set(demands) == active and all(v == 4 for v in demands.values())
        assert all(v == 4 for v in loads.values())
        checks["seven-layer covers"] += 1
        full_toll = sum(prices[e] for e in loads)
        tolls = []
        for basis in combinations(range(1, 8), 3):
            i, j, k = basis
            if i ^ j ^ k == 0:
                continue
            assert project(selected[i]) | project(selected[j]) | project(selected[k]) == active
            tolls.append(sum(prices[e] for q in basis for e in selected[q]))
            checks["three-layer covers"] += 1
        assert Fraction(sum(tolls), len(tolls)) == Fraction(12*full_toll, 7)
        checks["mean basis toll"] += 1


def cut_prices():
    for _ in range(150):
        n = rng.randint(2, 10)
        m = rng.randint(2, 6)
        X = nx.path_graph(n)
        for _ in range(3):
            X.add_edge(*rng.sample(range(n), 2))
        Z = set(X)
        tok = [(rng.randrange(n), n + j) for j in range(m)]
        X.add_edges_from(tok)
        nx.add_path(X, list(range(n, n + m)))
        U = X.subgraph(Z)
        d = {(i, j): 2 + nx.shortest_path_length(U, tok[i][0], tok[j][0])
             for i, j in combinations(range(m), 2)}
        cuts = {frozenset(i for i in range(m) if mask & (1 << i)): rng.randrange(1, 5)
                for mask in range(1, (1 << (m-1)))}
        lam = min(Fraction(cost, sum(p for S, p in cuts.items()
                                    if (i in S) != (j in S)))
                  for (i, j), cost in d.items())
        E = even_sets(X)
        for W in E:
            O = {i for i, e in enumerate(tok) if e in W}
            total = sum(p for S, p in cuts.items() if len(S & O) % 2)
            assert lam * total <= sum(x in Z or y in Z for x, y in W)
            checks["token charges on even sets"] += 1
        covered = set().union(*E)
        assert lam * sum(cuts.values()) <= sum(x in Z or y in Z for x, y in covered)
        checks["simultaneous overlapping cut systems"] += 1


if __name__ == "__main__":
    central_classes()
    layers()
    cut_prices()
    for key in sorted(checks):
        print(key, checks[key])
    print("All checks passed")
