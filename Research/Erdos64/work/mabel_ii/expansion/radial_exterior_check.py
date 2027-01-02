"""Finite tests for the expanded-star and separated-class arguments."""
from collections import Counter
from fractions import Fraction
import itertools
import random

import networkx as nx

rng = random.Random(844)
checks = Counter()


def even_sets(G):
    cycles = list(nx.cycle_basis(G))
    basis = [{tuple(sorted((u, v))) for u, v in zip(C, C[1:] + C[:1])}
             for C in cycles]
    for mask in range(1 << len(basis)):
        edges = set()
        for j, C in enumerate(basis):
            if mask & (1 << j):
                edges ^= C
        yield edges


def split_stars():
    for _ in range(450):
        n = rng.randint(2, 7)
        labels = set(range(n))
        G = nx.Graph()
        G.add_nodes_from(labels)
        for i in range(1, n):
            if rng.random() < .7:
                G.add_edge(i, rng.randrange(i))
        H = G.copy()
        starts = 100
        stars = []
        for owner in range(n, n + rng.randint(1, 3)):
            W = rng.sample(sorted(labels), rng.randint(2, min(n, 4)))
            r = rng.randint(1, 6)
            T = nx.Graph()
            T.add_node(starts)
            for i in range(1, r):
                T.add_edge(starts + i, starts + rng.randrange(i))
            starts += r
            endpoints = {x: rng.choice(list(T)) for x in W}
            stars.append((owner, W, T, endpoints))
            H.add_edges_from(T.edges())
            G.add_edges_from((owner, x) for x in W)
            H.add_edges_from((endpoints[x], x) for x in W)
        images = set()
        for E in even_sets(G):
            extended = {e for e in E if set(e) <= labels}
            for owner, W, T, endpoints in stars:
                selected = [x for x in W if (x, owner) in E]
                assert len(selected) % 2 == 0
                extended |= {(x, endpoints[x]) for x in selected}
                for a, b in T.edges():
                    part = T.copy()
                    part.remove_edge(a, b)
                    side = nx.node_connected_component(part, a)
                    if sum(endpoints[x] in side for x in selected) % 2:
                        extended.add(tuple(sorted((a, b))))
            parity = Counter(v for e in extended for v in e)
            assert all(i % 2 == 0 for i in parity.values())
            assert all(H.has_edge(*e) for e in extended)
            images.add(frozenset(extended))
            checks["even-set extensions"] += 1
        assert images == set(map(frozenset, even_sets(H)))
        oldbridges = {tuple(sorted(e)) for e in nx.bridges(G)}
        newbridges = {tuple(sorted(e)) for e in nx.bridges(H)}
        for owner, W, T, endpoints in stars:
            for x in W:
                assert ((x, owner) in oldbridges) == ((x, endpoints[x]) in newbridges)
                checks["preserved incidence statuses"] += 1


def connector_prices():
    gamma = Fraction(1, 17)
    c = Fraction(1, 5)
    gain = gamma * c / 8
    for _ in range(1000):
        D = rng.randint(10000, 1000000)
        h = int(gamma * c * D / 16)
        R = rng.randint(1, 100000)
        # A tree edge pays half its unit length at each visiting piece.
        lower = [gamma * c * D / 2, -R * D, -Fraction(1, 2)]
        charged = [gain * D, -R * D - h, -Fraction(1, 2) - h]
        for a, b in itertools.product(range(3), repeat=2):
            assert lower[a] + lower[b] - 2 * h >= charged[a] + charged[b]
            if a < 2 and b < 2:
                assert gamma * c * D / 2 >= charged[a] + charged[b]
            checks["piece connector prices"] += 1


def classes():
    for _ in range(600):
        n = rng.randint(2, 12)
        G = nx.complete_graph(n)
        for a, b in G.edges():
            G[a][b]["weight"] = rng.randint(1, 16)
        T = nx.minimum_spanning_tree(G)
        for d in range(1, 18):
            short = nx.Graph()
            short.add_nodes_from(G)
            short.add_edges_from((a, b) for a, b, w in G.edges(data="weight") if w < d)
            m = nx.number_connected_components(short)
            assert m - 1 == sum(w >= d for a, b, w in T.edges(data="weight"))
            checks["proper-distance threshold ranks"] += 1
    for _ in range(1100):
        J = rng.randint(3, 10**3)
        mu = 20 * J
        j = rng.randrange(J)
        curr = pow(mu, J + 1 - j)
        nxt = curr // mu
        needed = (curr - J + nxt - 1) // nxt
        assert needed >= mu // 2
        leaves = rng.randint(1, 10**5)
        r = leaves * J
        e = leaves * needed
        assert 10 * r <= e
        checks["decreasing-threshold absorptions"] += 1


def terminal_feet():
    for _ in range(450):
        n = rng.randrange(3, 30)
        G = nx.path_graph(n)
        for j in range(3):
            G.add_edge(*rng.sample(range(n), 2))
        L = list(range(n, n+rng.randrange(2, 16)))
        start = L[-1] + 1
        for v in L:
            for u in rng.sample(range(n), rng.randrange(1, 3)):
                price = rng.randrange(2, 12)
                nx.add_path(G, [u, *range(start, start+price-1), v])
                start += price
        dist = {x: nx.single_source_shortest_path_length(G, x) for x in L}
        D = min(dist[x][y] for x, y in itertools.combinations(L, 2))
        used = set()
        for x in L:
            y = min((y for y in L if y != x), key=lambda a: dist[x][a])
            P = nx.shortest_path(G, x, y)[1:1 + D // 3]
            assert len(P) == D // 3 and not set(P) & (used | set(L))
            used.update(P)
            checks["disjoint label prefixes"] += 1


if __name__ == "__main__":
    split_stars()
    connector_prices()
    classes()
    terminal_feet()
    for name in sorted(checks):
        print(name, checks[name])
    print("All checks passed")
