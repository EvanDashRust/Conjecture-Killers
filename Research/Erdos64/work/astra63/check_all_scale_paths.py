"""Finite transfer test for all_scale_paths. Requires NetworkX.
The test checks geometry even with arbitrary short cycles.
"""
from collections import Counter
from random import Random
from itertools import pairwise
import networkx as nx

R = Random(645674)
C = Counter()


def test():
    # Unit spine of blocks, optionally with chords and with several exterior arcs.
    n = R.randint(18, 56)
    G = nx.path_graph(n)
    a = 0
    while a < n-1:
        b = min(n-1, a+R.randint(1, 4))
        if b-a > 1 or R.random() < .9:
            verts = list(range(a, b+1))
            verts.extend(range(len(G), len(G)+max(0, 4-len(verts))))
            G.add_edges_from((x, y) for x in verts for y in verts if x < y)
        a = b
    A = set(G)
    x, y = len(G), len(G)+1
    nx.add_path(G, [0, x, y, n-1])
    for i in range(R.randrange(6)):
        a = R.randrange(1, n-1)
        z = len(G)
        nx.add_path(G, [a, z, R.choice([x, y])])
    assert nx.is_biconnected(G)
    F = G.subgraph(A).copy()
    names = list(range(-R.randint(2, 5), 0))
    F.add_nodes_from(names)
    for a in sorted(A):
        for _ in set(G[a])-A:
            F.add_edge(a, R.choice([b for b in names if b not in F[a]]))
    assert all(len(F[a]) == len(G[a]) for a in A)
    F = F.subgraph(nx.node_connected_component(F, 0))
    marks = set(names) & set(F) | {0, n-1}
    marks.update(x for x in F if len(F[x]) < 3)
    blocks = list(nx.biconnected_components(F))
    art = set(nx.articulation_points(F))
    B = nx.Graph()
    B.add_nodes_from(range(len(blocks)))
    for i, b in enumerate(blocks):
        B.add_edges_from((i, ('a', v)) for v in b & art)
    assert nx.is_tree(B)
    special = set()
    for i, b in enumerate(blocks):
        if b & marks or len(b & art) >= 3:
            special.add(i)
    clean = [i for i in range(len(blocks)) if i not in special]
    A2 = nx.Graph()
    A2.add_nodes_from(clean)
    for v in art:
        nb = sorted(B[('a', v)])
        if len(nb) == 2 and not special.intersection(nb):
            A2.add_edge(*nb)
    C['blocks'] += len(blocks)
    C['merged-label tests'] += len(marks & set(names)) < len(G) - len(A)
    seen = set()
    for chain in nx.connected_components(A2):
        if len(chain) < 2:
            continue
        W = set().union(*(blocks[i] for i in chain))
        assert W <= A and not W & marks
        ends = {v for v in W & art if set(B[('a', v)]) - chain}
        assert len(ends) == 2
        path = list(range(n))
        used = {t for t, (a, b) in enumerate(pairwise(path)) if a in W and b in W}
        if not used:
            continue
        u, v = sorted(ends)
        assert used == set(range(u, v))
        assert u not in G[v]
        inside = W - ends
        assert not seen & inside
        seen.update(inside)
        assert all(set(G[x]) <= W for x in inside)
        assert nx.has_path(G.subgraph(set(G)-inside), u, v)
        assert any(not nx.has_path(G.subgraph(W-{j}),u,v) for j in art & inside)
        C['genuine bypasses'] += 1
        C['physical interior stars'] += len(inside)
    C['graphs'] += 1


for _ in range(1050):
    test()
assert C['genuine bypasses'] > 500
for k in sorted(C):
    print(k, C[k])
