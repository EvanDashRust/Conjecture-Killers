"""Run python -B shared_clock_owner_check.py with NetworkX."""

from itertools import combinations
from random import Random

import networkx as nx

rng = Random(6900117)


def core(h, T):
    k = h.copy()
    k.add_node(-1)
    k.add_edges_from((-1, t) for t in T)
    sites = set(T)
    for block in nx.biconnected_components(k):
        if -1 in block:
            sites.update(block - {-1})
    return sites


def fan_to_another_rail(h, T, extra, b):
    # Try the prescribed external tip with a second tip by Menger.
    for a in T - {extra}:
        k = h.copy()
        k.add_edges_from([(a, -2), (extra, -2)])
        if nx.node_connectivity(k, b, -2) >= 2:
            return True
    return False


def owners():
    tested = pairs = initial = long = 0
    for case in range(160):
        order = rng.randint(6, 25)
        w = nx.random_labeled_tree(order, seed=rng)
        T = set(range(order, order + rng.randint(3, 8)))
        g = w.copy()
        for t in T:
            g.add_edge(t, rng.randrange(order))
        points = []
        for x in T:
            a, = g[x]
            h = g.subgraph(set(g) - {x})
            K = core(h, T - {x})
            if a in K:
                b, V = a, set()
                initial += 1
            else:
                V = nx.node_connected_component(h.subgraph(set(h) - K), a)
                boundary = set(nx.node_boundary(g, V))
                assert x in boundary and len(boundary) == 2
                b, = boundary - {x}
                assert b in w
                for _, U, y in points:
                    assert not V & U and y not in V and b not in U
                    pairs += 1
                points.append((x, V, b))
            t = rng.choice(sorted(T - {x}))
            h = g.subgraph((set(w) - V) | (T - {x}))
            assert fan_to_another_rail(h, T - {x}, t, b)
            tested += 1
        for L in (3, 6, 9):
            used = set()
            for x in sorted(T):
                path = min((nx.shortest_path(g, x, t) for t in T - {x}), key=len)
                if len(path) <= L + 1:
                    continue
                paid = set(path[1: L // 3 + 1])
                assert not used & paid
                used |= paid
                long += 1
    return tested, initial, pairs, long


def multiplicity():
    count = 0
    for z in range(1, 32):
        for r in range(1, 64):
            for k in range(1, 20):
                bound = r + 2 * k * (z + r)
                if 8 * k * r < bound:
                    assert bound <= 4 * k * z
                    count += 1
    return count


if __name__ == "__main__":
    print("Owner tests, early splits, distinct interior pairs, long starts", owners())
    print("High-destination numerical bounds", multiplicity())
