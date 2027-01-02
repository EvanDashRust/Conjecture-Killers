"""Finite clique and tree-depth checks for shared_sparse_torso.md."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


rng = Random(204021)
stats = Counter()


def depth_forest(T, bags, K, vertices):
    edges = list(K.subgraph(vertices).edges)
    if not edges:
        return {v: None for v in vertices}
    paid = Counter()
    for x, y in edges:
        possible = [i for i in T if {x, y} <= bags[i]]
        assert possible
        paid[rng.choice(possible)] += 1
        stats["edge assignments"] += 1
        stats["multiple choices"] += len(possible) > 1
    i = next(i for i in T if all(2*sum(paid[t] for t in C) <= len(edges)
              for C in nx.connected_components(T.subgraph(set(T)-{i}))))
    B = sorted(bags[i] & vertices)
    assert len(B)**2 <= 4*len(edges)
    parents = {}
    for j, v in enumerate(B):
        parents[v] = B[j-1] if j else None
    for C in nx.connected_components(K.subgraph(vertices-set(B))):
        assert 2*K.subgraph(C).number_of_edges() <= len(edges)
        parts = depth_forest(T, bags, K, C)
        for v, parent in parts.items():
            parents[v] = parent if parent is not None or not B else B[-1]
    assert set(parents) == vertices
    stats["centroids"] += 1
    return parents


def ancestors(root, parents):
    A = set()
    while root is not None:
        assert root not in A
        A.add(root)
        root = parents[root]
    return A


def depth_check():
    T = nx.random_labeled_tree(rng.randrange(3, 14), seed=rng.randrange(1 << 30))
    n = rng.randrange(6, 25)
    K = nx.Graph()
    K.add_nodes_from(range(n))
    bags = {i: set() for i in T}
    for x in K:
        a = rng.choice(list(T))
        for _ in range(rng.randint(1, 2)):
            b = rng.choice(list(T))
            for i in nx.shortest_path(T, a, b):
                bags[i].add(x)
    for B in bags.values():
        K.add_edges_from(combinations(sorted(B), 2))
    G = K.copy()
    for x, y in list(G.edges):
        if rng.randrange(2):
            G.remove_edge(x, y)
    leaves = []
    for _ in range(12):
        B = bags[rng.choice(list(T))]
        neighbors = set(rng.sample(sorted(B), rng.randint(0, len(B))))
        V = set(range(len(G), len(G)+rng.randint(1, 5)))
        G.add_nodes_from(V)
        G.add_edges_from(combinations(sorted(V), 2))
        for v in V:
            G.add_edges_from((v, x) for x in neighbors)
        leaves.append((V, neighbors))
    for _ in range(3):
        F = {v for v in G if rng.randrange(3)}
        U = F.intersection(K)
        parent = depth_forest(T, bags, K, U)
        depth = {x: len(ancestors(x, parent)) for x in U}
        actual = max(depth.values(), default=0)
        assert (max(0, actual-1))**2 <= 49*K.subgraph(U).number_of_edges()
        for vertices, exterior in leaves:
            targets = U & exterior
            base = max(targets, key=depth.get) if targets else None
            assert not targets or targets <= ancestors(base, parent)
            for x in sorted(vertices & F):
                parent[x] = base
                base = x
            stats["private attachments"] += 1
        tree = {v: ancestors(v, parent) for v in F}
        assert max(map(len, tree.values()), default=0) <= actual + 5
        assert all(x in tree[y] or y in tree[x] for x, y in G.subgraph(F).edges)
        stats["restrictions"] += 1


for _ in range(200):
    depth_check()
for name in sorted(stats):
    print(name, stats[name])
