"""Rooted level tree, disjoint open bands, and transfer to a centroid part."""
from collections import Counter
from itertools import combinations
import random
import networkx as nx

rng = random.Random(846)
C = Counter()


def quotient(G, root):
    level = nx.single_source_shortest_path_length(G, root)
    owner = {}
    T = nx.DiGraph()
    group = {}
    mass = {}
    for a in range(max(level.values())+1):
        high = {x for x in G if level[x] >= a}
        for K in nx.connected_components(G.subgraph(high)):
            current = {x for x in K if level[x] == a}
            node = min(current)
            T.add_node(node)
            group[node] = K
            mass[node] = current
            for x in current:
                owner[x] = node
            if a:
                parents = {owner[y] for x in current for y in G[x] if level[y] == a-1}
                assert len(parents) == 1
                T.add_edge(next(iter(parents)), node)
    assert nx.is_arborescence(T)
    return level, T, group, mass


def chain_checks():
    for _ in range(120):
        n = rng.randint(40, 90)
        G = nx.cycle_graph(n)
        for i in range(rng.randrange(8)):
            G.add_edge(*rng.sample(range(n), 2))
        d, T, group, mass = quotient(G, rng.randrange(n))
        pool = set(rng.sample(range(n), rng.randint(n//2, n)))
        t = rng.randint(1, max(1, len(pool)//15))
        heavy = {v for v in T if len(group[v] & pool) >= t}
        branches = {v for v in heavy if len(set(T[v]) & heavy) >= 2}
        assert len(branches) <= len(pool) / t
        eligible = {v for v in heavy - branches if len(group[v] & pool) <= len(pool)-t}
        remaining = set()
        chains = list(nx.weakly_connected_components(T.subgraph(eligible)))
        for chain in chains:
            order = sorted(chain, key=d.__getitem__)
            assert all(T.has_edge(u, v) for u, v in zip(order, order[1:]))
            length = rng.randint(2, 6)
            for i in range(0, len(order)-length, length+1):
                u, v = order[i], order[i+length]
                band = group[u] - mass[u] - group[v]
                assert not band & remaining
                remaining |= band
                assert set(nx.node_boundary(G, band)) <= mass[u] | mass[v]
                C["disjoint tree bands"] += 1
        assert len(chains) <= 4*len(pool)/t
        C["heavy-subtree counts"] += 1


def centroid_test():
    for _ in range(110):
        n = rng.randint(15, 42)
        G = nx.cycle_graph(n)
        for i in range(rng.randint(n//2, 2*n)):
            G.add_edge(*rng.sample(range(n), 2))
        d, T, group, mass = quotient(G, rng.randrange(n))
        pool = set(rng.sample(range(n), rng.randint(8, n)))
        h = len(pool)
        U = T.to_undirected()
        centroid = next(v for v in T if all(
            sum(len(pool & mass[x]) for x in part) <= h/2
            for part in nx.connected_components(U.subgraph(set(T)-{v}))))
        S = mass[centroid]
        assert all(len(W & pool) <= h/2
                   for W in nx.connected_components(G.subgraph(set(G)-S)))
        # Unit capacities throughout, including terminal hits.
        D = nx.DiGraph()
        for x in G:
            D.add_edge(2*x, 2*x+1, capacity=1)
            for y in G[x]:
                D.add_edge(2*x+1, 2*y, capacity=n)
        for x in pool:
            D.add_edge(-1, 2*x, capacity=n)
        for y in S:
            D.add_edge(2*y+1, -2, capacity=n)
        k, result = nx.maximum_flow(D, -1, -2)
        endpoints = {y for y in S if result[2*y+1][-2]}
        assert k == len(endpoints)
        C["centroid projections"] += 1
        for j in range(1, 3):
            for B in rng.sample(list(combinations(range(n), j)), min(20, math.comb(n, j))):
                H = G.subgraph(set(G) - set(B))
                largest = max(nx.connected_components(H), key=lambda W: len(pool & W))
                lost = h - len(pool & largest)
                assert len(endpoints - largest) <= lost + j
                C["projected retention inequalities"] += 1


if __name__ == "__main__":
    import math
    chain_checks()
    centroid_test()
    for k in sorted(C):
        print(k, C[k])
    print("All checks passed")
