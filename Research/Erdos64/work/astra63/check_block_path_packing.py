"""Synthetic block-tree checks with true outside bypasses.
Requires networkx. No finite check of asymptotic or minimum-order inputs.
"""
from collections import Counter
from itertools import count
from random import Random
import networkx as nx

cnt = Counter()
rng = Random(144457)


def graph():
    fresh = count()
    G = nx.Graph()
    G.add_node(next(fresh))
    for _ in range(rng.randint(3, 25)):
        center = rng.choice(list(G))
        i = rng.randrange(4)
        k = rng.randrange(4, 11)
        block = [nx.path_graph(2), nx.cycle_graph(k),
                 nx.wheel_graph(k), nx.complete_graph(k)][i]
        names = {0: center}
        names.update({v: next(fresh) for v in range(1, len(block))})
        G.add_edges_from((names[a],names[b]) for a,b in block.edges)
    return G


def test():
    F = graph()
    Z = {v for v in F if len(F[v]) < 3}
    centers = {}
    T = nx.Graph()
    cut = set(nx.articulation_points(F))
    for i,B in enumerate(nx.biconnected_components(F)):
        b = ("B",i)
        centers[b] = B
        T.add_edges_from((b,v) for v in B)
        if len(B & cut) <= 1:
            Z.add(rng.choice(sorted(B-cut)))
    assert nx.is_tree(T)

    avail = set(F)
    rows = []
    while len(avail) > len(F)/3:
        H = F.subgraph(avail)
        starts = [v for v in H if H[v]]
        if not starts:
            break
        P = [rng.choice(starts)]
        avail.remove(P[-1])
        for j in range(rng.randint(1, 17)):
            choices = sorted(set(F[P[-1]]) & avail)
            if not choices:
                break
            P.append(rng.choice(choices))
            avail.remove(P[-1])
        assert len(P) > 1
        rows.append(P)
        Z |= {P[0],P[-1]}

    # A further actual site attached just to the marks.
    G = F.copy()
    G.add_edges_from((-1,v) for v in sorted(Z))
    assert nx.is_biconnected(G)
    U = T.copy()
    while True:
        leaves = [v for v in U if len(U[v]) == 1 and v not in Z]
        if not leaves:
            break
        U.remove_nodes_from(leaves)
    assert set(centers) <= set(U)
    assert all(len(T[v]) == 1 for v in set(T)-set(U))
    branch = {b for b in centers if len(U[b]) >= 3}
    assert sum(len(U[b]) for b in branch) <= 3*len(Z)
    split = Z|{v for v in F if v in U and len(U[v]) >= 3}
    for b in branch:
        split.update(U[b])
        K = F.subgraph(centers[b])
        assert all(len(K[v]) >= 3 for v in set(K)-set(U[b]))
    parts = []
    for v in split:
        for w in U[v]:
            if w in branch:
                continue
            walk = [v,w]
            while walk[-1] not in split:
                x,y = walk[-2:]
                choices = set(U[y]) - {x}
                assert len(choices) == 1
                walk.append(choices.pop())
            if walk[0] > walk[-1]:
                continue
            B = set(walk[1::2])
            ends = {walk[0],walk[-1]}
            vertices = set().union(*(centers[b] for b in B))
            inside = vertices - ends
            assert not inside.intersection(Z)
            assert all(set(G[t]) <= vertices for t in inside)
            outside = G.subgraph(set(G)-inside).copy()
            if outside.has_edge(walk[0],walk[-1]):
                outside.remove_edge(walk[0],walk[-1])
            assert nx.has_path(outside,walk[0],walk[-1])
            parts.append((B,inside))
            cnt["multi_block_regions" if len(B)>=2 else "single_block_regions"] += 1

    assert sum(len(B) for B,_ in parts) + len(branch) == len(centers)
    assert len(parts) <= 6*len(Z)
    assert sum(len(I) for _,I in parts) == len(set().union(*(I for _,I in parts)))
    count_visits = Counter()
    links = nx.Graph()
    for i, row in enumerate(rows):
        projection = nx.shortest_path(T,row[0],row[-1])
        assert set(projection) <= set(U)
        use = set(projection[1::2])
        assert sum(len(set(row)&centers[b])-1 for b in use) == len(row)-1
        count_visits.update(use)
        for B,_ in parts:
            if use.intersection(B):
                assert B <= use
        links.add_edges_from((i,b) for b in use)
    assert nx.is_forest(links)
    shared = {b for b,v in count_visits.items() if v >= 2}
    assert shared <= branch
    visits = sum(count_visits[b] for b in shared)
    assert visits <= 2*len(rows)
    cnt["instances"] += 1
    cnt["row_paths"] += len(rows)
    cnt["shared_block_visits"] += visits


for _ in range(225):
    test()
for key in sorted(cnt):
    print(key,cnt[key])
