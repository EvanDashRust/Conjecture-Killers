"""Run python -B shared_geodesic_packing_check.py with NetworkX 3."""
import itertools as it
from fractions import Fraction

import networkx as nx


def square_free(G):
    return all(len(set(G[x]) & set(G[y])) <= 1 for x,y in it.combinations(G, 2))


def forest_trial(F, ends, G):
    labels = {u for v in F for u in G[v] if u in ends}
    neighbors = {v: set(G[v]) & labels for v in F}
    low = {v for v in F if F.degree(v) + len(neighbors[v]) < 3}
    marks = low | {v for v in F if F.degree(v) != 2}
    leaf_pairs = [frozenset(sorted(neighbors[v])[:2])
                  for v in F if F.degree(v) < 2 and v not in low]
    assert all(len(p) == 2 for p in leaf_pairs)
    assert len(set(leaf_pairs)) == len(leaf_pairs) <= 2*len(labels)
    assert len(marks) <= 2*(len(low)+len(leaf_pairs))
    runs = F.subgraph(set(F)-marks)
    parts = list(nx.connected_components(runs))
    assert len(parts) <= len(marks)
    paths = []
    for part in parts:
        root = next(v for v in part if runs.degree(v) <= 1)
        chain = list(nx.dfs_preorder_nodes(runs, root))
        for i in range(0, len(chain)-2, 3):
            a, b = min(neighbors[chain[i]]), min(neighbors[chain[i+2]])
            assert a != b
            paths.append(frozenset((a,b)))
    assert len(paths) == len(set(paths)) <= 2*len(labels)
    assert len(F) <= 6*len(low)+18*len(labels)
    return len(low)


def trial(G, Q, Y, potential):
    off = set(G) - set(Q)
    H = G.subgraph(off-Y)
    F = nx.minimum_spanning_tree(H)
    r = H.number_of_edges()-F.number_of_edges()
    m = 2*r + sum(G.degree(v) < 3 for v in off)
    y = len(Y)
    old = set()
    for h in range(1, 2+max(potential.values())):
        W = {v for v in H if any(abs(potential[v]-potential[u]) <= h for u in Y)}
        ends = {q for q in Q if any(abs(potential[q]-potential[u]) <= h+1 for u in Y)}
        assert len(Y|ends) <= (2*h+4)*y
        low = forest_trial(F.subgraph(W), Y|ends, G)
        assert low <= m + len(W-old)
        assert 6*len(old) <= 5*len(W)+6*m+18*(2*h+4)*y
        if h == 1:
            assert len(W) <= 6*m + 324*y
        old = W


def cuts(G, potential, L):
    costs = []
    for shift in range(L):
        strips = {v: (potential[v]+shift)//L for v in G}
        costs.append(sum(sum(strips[u] == strips[v] for u in G[v]) < 3 for v in G))
    assert sum(costs) <= L*sum(G.degree(v) < 3 for v in G) + 2*len(G)


if __name__ == "__main__":
    # Sum (2h+4) q^(h-2) over h>=2.
    q = Fraction(5,6)
    assert 1/(1-q) == 6
    assert Fraction(3,2)*(8/(1-q)+2*q/(1-q)**2) == 162
    assert 15444*7 == 108108
    assert 15444*162 == 2501928 and 2501928*8+9 == 20015433
    ng = nq = ny = strips = 0
    for G in nx.graph_atlas_g():
        if not G or not nx.is_connected(G) or not square_free(G):
            continue
        ng += 1
        for source in G:
            potential = nx.single_source_shortest_path_length(G, source)
            for L in (2,3,4):
                cuts(G, potential, L)
                strips += 1
            for sink in G:
                if sink < source:
                    continue
                Q = nx.shortest_path(G, source, sink)
                nq += 1
                off = sorted(set(G)-set(Q))
                for Y in (set(), set(off[:1]), set(off[::2])):
                    trial(G, Q, Y, potential)
                    ny += 1
    print("Atlas graphs", ng, "geodesics", nq, "layer trials", ny, "strip tests", strips)
    print("Layer coefficients 6 and 162, projection c=8 coefficient 20015433")
