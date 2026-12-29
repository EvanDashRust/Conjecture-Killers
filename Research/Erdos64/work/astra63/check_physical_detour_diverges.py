"""Finite projection tests for physical_detour_diverges.md (NetworkX 3.7).

Test arbitrary 2-connected graphs. Only geometry and routing are checked.
The fixtures need not avoid powers and need not realize comparison minima.
"""
import random
from itertools import combinations, product
import networkx as nx


def subsets(S):
    for k in range(len(S)+1):
        for W in combinations(sorted(S), k):
            yield frozenset(W)


def exterior(G, U):
    return {v for u in U for v in G[u]} - U


def pats(G, x, y):
    return {len(P)-1 for P in nx.all_simple_paths(G, x, y)}


def intervals(P):
    return list(zip(P, P[1:]))


def compress(G, Z):
    pool = [U for U in subsets(set(G)-Z) if U and len(exterior(G, U)) <= 2]
    shore = [U for U in pool if not any(U < V for V in pool)]
    inner = set().union(*shore)
    assert len(inner) == sum(map(len, shore))
    R = G.subgraph(set(G)-inner).copy()
    for a, b in R.edges:
        R[a][b]['menu'] = {1}
    seen = set()
    for U in shore:
        a, b = sorted(exterior(G, U))
        assert a not in inner and b not in inner and (a,b) not in seen
        seen.add((a,b))
        B = G.subgraph(U | {a,b}).copy()
        menu = pats(B, a, b)
        assert menu
        B.add_edge(a,b)
        assert nx.is_biconnected(B)
        R.add_edge(a,b,menu=menu)
    assert nx.is_biconnected(R)
    J = R.copy()
    J.add_edges_from(combinations(Z, 2))
    for x, y in combinations(J, 2):
        assert nx.is_connected(J.subgraph(set(J)-{x,y}))
    return R, len(shore)


def keyset(P):
    return {tuple(sorted(e)) for e in intervals(P)}


def checks(G, Z):
    R, t = compress(G, Z)
    x, y = sorted(Z)[:2]
    sums = set()
    for P in nx.all_simple_paths(R, x, y):
        sums.update(sum(p) for p in product(*(R[a][b]['menu'] for a,b in intervals(P))))
    assert sums == pats(G, x, y)
    base = keyset(nx.shortest_path(R, x, y))
    joint = set()
    for T in nx.edge_disjoint_paths(R, x, y):
        H = R.copy()
        H.remove_edges_from(base - keyset(T))
        B = keyset(nx.shortest_path(H, x, y))
        joint.update(base ^ B)
        E = nx.Graph()
        E.add_edges_from(base ^ B)
        assert all(d % 2 == 0 for _,d in E.degree)
    assert base <= joint
    return t


def fixtures():
    rng = random.Random(722)
    count = shores = 0
    for G in nx.graph_atlas_g():
        if len(G) < 4 or not nx.is_biconnected(G):
            continue
        v = set(G)
        must = {x for x in v if G.degree(x) == 2}
        for T in subsets(v - must):
            Z = must | T
            if len(Z) < 4:
                continue
            count += 1
            shores += checks(G, Z)
    print("marked atlas systems", count, "compressed shores", shores)
    count = shores = 0
    for _ in range(160):
        n = rng.randrange(4, 7)
        G = nx.cycle_graph(n)
        Z = set(G)
        for u,v in list(G.edges):
            if rng.random() < .65:
                a,b = len(G),len(G)+1
                G.add_edges_from([(u,a),(a,v),(a,b),(u,b),(b,v)])
        count += 1
        shores += checks(G, Z)
    print("extra systems", count, "compressed shores", shores)


if __name__ == '__main__':
    assert __debug__
    fixtures()
