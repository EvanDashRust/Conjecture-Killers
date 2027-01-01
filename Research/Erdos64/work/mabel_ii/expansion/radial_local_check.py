"""Geometric controls for split stars and local turn tails.

Use all connected graph atlas representatives through seven vertices.
Cycles are actual undirected simple cycles. Test the order-free geometry
without dyadic exclusion or any one-defect comparison.
"""
from collections import Counter
from itertools import combinations

import networkx as nx


C = Counter()


def edge(u, v):
    return (u, v) if u < v else (v, u)


def pairs(cycle):
    return tuple(zip(cycle, cycle[1:] + cycle[:1]))


def add_echelon(piv, mask):
    while mask:
        b = mask.bit_length() - 1
        if b not in piv:
            piv[b] = mask
            return True
        mask ^= piv[b]
    return False


def geom(G):
    C["connected atlas graphs"] += 1
    edges = {edge(*e): i for i, e in enumerate(G.edges)}
    B = len(edges) + 1 - len(G)
    cycles = sorted(nx.simple_cycles(G), key=len)
    masks = [sum(1 << edges[edge(u, v)] for u, v in pairs(c)) for c in cycles]
    through = {v: [] for v in G}
    for cycle in cycles:
        for i, v in enumerate(cycle):
            through[v].append((cycle[i-1], cycle[(i+1) % len(cycle)], cycle))
    for v in G:
        C["center evaluations"] += 1
        H = nx.restricted_view(G, [v], [])
        labels = sorted(G[v])
        prices = nx.Graph()
        prices.add_nodes_from(labels)
        for x, y in combinations(labels, 2):
            if nx.has_path(H, x, y):
                d = nx.shortest_path_length(H, x, y)
                prices.add_edge(x, y, weight=d + 2)
                assert d + 2 == min(len(c) for i, j, c in through[v] if {i, j} == {x, y})
                C["shortest turn prices"] += 1
        T = nx.minimum_spanning_tree(prices)
        r = nx.number_connected_components(prices)
        assert r == sum(v in b for b in nx.biconnected_components(G))
        for L in range(3, len(G) + 1):
            staff = nx.utils.UnionFind(labels)
            seen = []
            for x, y, c in through[v]:
                if len(c) > L:
                    continue
                staff.union(x, y)
                seen.append((x, y, c))
            count = len(set(staff[x] for x in labels))
            assert sum(w > L for _, _, w in T.edges(data="weight")) == count - r
            C["threshold tree counts"] += 1
            for (x, y, c), (u, w, f) in combinations(seen, 2):
                if staff[x] != staff[u]:
                    assert set(c) & set(f) == {v}
                    C["distinct turn class meetings"] += 1
    if not B:
        return
    for L in range(3, len(G) + 1):
        classes = nx.utils.UnionFind(edges)
        piv = {}
        for cycle, mask in zip(cycles, masks):
            if len(cycle) > L:
                break
            classes.union(*(edge(x, y) for x, y in pairs(cycle)))
            add_echelon(piv, mask)
        short_dim = len(piv)
        support = 0
        for mask in masks:
            if add_echelon(piv, mask):
                support |= mask
        assert len(piv) == B
        C["short quotient bases"] += 1
        excess = 0
        for block in nx.biconnected_components(G):
            if len(block) < 3:
                continue
            W = G.subgraph(block)
            for v in W:
                groups = nx.utils.UnionFind(W[v])
                for x, y, cycle in through[v]:
                    if len(cycle) <= L and x in W:
                        groups.union(x, y)
                names = {groups[x] for x in W[v]}
                if len(names) > 1:
                    assert {groups[x] for x in W[v] if support & (1 << edges[edge(x, v)])} == names
                    C["all nontrivial classes met"] += 1
                    excess += len(names) - 1
                if len({classes[edge(v, x)] for x in W[v]}) == 1:
                    continue
                F = nx.restricted_view(W, [v], [])
                m, a, b = min((nx.shortest_path_length(F, x, y), x, y)
                              for x, y in combinations(W[v], 2)
                              if classes[edge(x, v)] != classes[edge(y, v)])
                assert m + 2 > L
                for route in nx.all_shortest_paths(F, a, b):
                    cycle = [v] + route
                    for i, j in combinations(range(len(cycle)), 2):
                        gap = min(j - i, len(cycle) - j + i)
                        assert nx.shortest_path_length(W, cycle[i], cycle[j]) == gap
                    C["isometric first turns"] += 1
        assert excess <= 2 * support.bit_count()
        assert bool(B - short_dim) == bool(support)


if __name__ == "__main__":
    for G in nx.graph_atlas_g():
        if G and nx.is_connected(G):
            geom(G)
    print("NetworkX", nx.__version__)
    for key, value in sorted(C.items()):
        print(key, "=", value)
    print("PASS finite geometry through seven vertices. No asymptotic implication.")
