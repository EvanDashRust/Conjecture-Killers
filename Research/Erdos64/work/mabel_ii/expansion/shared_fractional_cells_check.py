"""Check fractional cut payments and the per-cell mass loss identity."""
from fractions import Fraction
from itertools import combinations
import networkx as nx


tests, local = 0, 0
for G in nx.graph_atlas_g():
    n = len(G)
    if n < 3 or n > 6 or not nx.is_connected(G):
        continue
    vertices = set(G)
    carriers = []
    for center in G:
        S = set(G[center]) | {center}
        carriers.append((S, set(G[center])))
    loads = {x: sum(x in S for S, L in carriers) for x in G}
    cost = Fraction(1, max(loads.values()))
    # A connected carrier gives cost one for separating two nonempty lists.
    for r in range(1, n):
        for side in combinations(G, r):
            A = set(side)
            cut = nx.Graph()
            cut.add_nodes_from(G)
            cut.add_edges_from(nx.edge_boundary(G, A))
            matching = nx.bipartite.maximum_matching(cut, top_nodes=A)
            cover = set(nx.bipartite.to_vertex_cover(cut, matching, top_nodes=A))
            total = Fraction(0)
            for S, L in carriers:
                if A & L and L - A:
                    assert S & cover
                    total += cost
            assert total <= len(cover)
            tests += 1
    # Local outward edges lie among the two charged lists.
    for r in range(1, n + 1):
        for set_U in combinations(G, r):
            U = set(set_U)
            damage = {v for v in U if not set(G[v]) <= U}
            for size in range(1, len(U) + 1):
                for seq in combinations(U, size):
                    A = set(seq)
                    T = set(nx.node_boundary(G, A)) & U
                    for S, L in carriers:
                        clean = (A & S)-damage
                        charged = ((A & damage) | T) & S
                        assert all((set(G[v]) & S)-clean <= charged for v in clean)
                        local += 1
# Rational checks of the only strict choices after writing c=1-2^-gamma.
for j in range(1, 100):
    c = Fraction(j, 200)
    omega, B = c/16, 100/c
    assert 2*omega + 2/B < c/4
    assert 2*omega + 7/B < c/4
    assert 1-c/4-(1-c) == 3*c/4
    assert 3*c/(16*B) < 1
print("fractional carrier cuts", tests)
print("local exposure checks", local)
print("constant choices", 99)
