"""Synthetic finite tests. Requires networkx.
Does not check the dyadic-free or asymptotic hypotheses.
"""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product, count
import random
import networkx as nx

rng = random.Random(41787)
cnt = Counter()


def test_colors():
    colors = (-1, 0, 1)
    patterns = []
    for a in product(colors, repeat=4):
        # Color renaming at each individual left vertex is harmless.
        if tuple(1-c if c >= 0 else -1 for c in a) >= a:
            patterns.append(a)
    orders = [list(permutations(range(4), n)) for n in (2, 3)]
    for rows in combinations_with_replacement(patterns, 3):
        cnt["color_instances"] += 1
        D = max(row.count(color) for row in rows for color in (0, 1))
        E = sum(4 - row.count(-1) for row in rows)
        if E <= 2*D+4:
            continue
        def good(i, a, b):
            return rows[i][a] >= 0 and rows[i][b] >= 0 and rows[i][a] != rows[i][b]
        if any(sum(good(i, a, b) for i in range(3)) >= 2
               for a, b in orders[0]):
            cnt["explicit_four"] += 1
        else:
            assert any(good(0, a, b) and good(1, b, c) and good(2, c, a)
                       for a, b, c in orders[1])
            cnt["explicit_six"] += 1


def test_cut():
    k = rng.randint(4, 16)
    T = rng.randint(3, 13)
    nextid = count()
    rows = [[next(nextid) for _ in range(T)] for _ in range(k)]
    G = nx.Graph()
    for row in rows:
        nx.add_path(G, row)

    H0 = [next(nextid) for _ in range(rng.randint(1, k+2))]
    S = H0 + [rng.choice(row) for row in rows if rng.random() < .7]
    G.add_nodes_from(H0)
    for row in rows:
        for a in row:
            if a in S:
                continue
            for _ in range(rng.randrange(4)):
                y = rng.choice(S)
                path = [a] + [next(nextid) for _ in range(rng.randrange(3))] + [y]
                nx.add_path(G, path)
    A = [set() for row in rows]
    for cc in nx.connected_components(G.subgraph(set(G)-set(S))):
        hit = [i for i,row in enumerate(rows) if cc.intersection(row)]
        assert len(hit) <= 1
        if hit:
            A[hit[0]].update(cc)
    F = nx.DiGraph()
    source, sink = -1, -2
    F.add_nodes_from((source,sink))
    links = set()
    inf = len(G)+1

    def edge(u,v,cap=inf):
        F.add_edge(u,v,capacity=cap)
    def inside(x):
        return ("in",x)
    def outside(x):
        return ("out",x)
    for y in S:
        edge(inside(y),outside(y),T)
        edge(outside(y),sink)
    for i, row in enumerate(rows):
        for x in A[i]:
            edge(inside(x),outside(x),1)
            if x in row:
                edge(source,inside(x))
            for y in G[x]:
                if y in S:
                    links.add((i,y))
                    edge(outside(x),inside((i,y)))
                else:
                    assert y in A[i]
                    edge(outside(x),inside(y))
    for i,y in links:
        edge(inside((i,y)),outside((i,y)),1)
        edge(outside((i,y)),inside(y))

    val, (before,after) = nx.minimum_cut(F, source, sink)
    def cut(x):
        return inside(x) in before and outside(x) in after
    H = {y for y in S if cut(y)}
    cnt["shared_cuts"] += len(H)
    cost = T * len(H)
    for i,row in enumerate(rows):
        X = {v for v in A[i] if cut(v)}
        Y = {y for j,y in links if j == i and cut((i,y))}
        cnt["private_cuts"] += len(X)
        cnt["local_cuts"] += len(Y)
        cost += len(X)+len(Y)
        U = set()
        for cc in nx.connected_components(G.subgraph(A[i]-X)):
            if cc.intersection(row):
                for v in cc:
                    assert set(G[v]) <= cc|X|Y|H
                U |= cc
        assert set(row) <= U|X|set(S)
    assert cost == val
    cnt["flow_instances"] += 1
    cnt["occupied_separators"] += len(S)-len(H0)


if __name__ == "__main__":
    test_colors()
    for _ in range(120):
        test_cut()
    for k in sorted(cnt):
        print(k,cnt[k])
