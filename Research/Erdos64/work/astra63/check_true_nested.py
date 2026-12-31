"""NetworkX. All 2-connected Atlas graphs and synthetic pairs sharing one site."""
from collections import Counter
from itertools import combinations
import networkx as nx

counts = Counter()


def exterior(G, U):
    return frozenset(w for v in U for w in G[v] if w not in U)


def sides(G):
    L = {}
    for x, y in combinations(G, 2):
        for U in nx.connected_components(G.subgraph(set(G)-{x, y})):
            U = frozenset(U)
            B = exterior(G, U)
            if len(B) == 2:
                L[U] = frozenset(G)-B-U
    return L


def test(G, L):
    for U, V in L.items():
        if not V:
            continue
        A = list(nx.connected_components(G.subgraph(V)))
        if len(A) > 1:
            counts['multiple'] += 1
        for C in A:
            assert exterior(G, C) == exterior(G, U)
        for C, D in L.items():
            if C < U:
                counts['strict'] += 1
                assert V < D
                assert (exterior(G, U)-exterior(G, C)) <= D
                for W in A:
                    z = next(iter(W))
                    assert W < nx.node_connected_component(G.subgraph(D), z)


B = []
for G in nx.graph_atlas_g():
    if len(G) < 3 or not nx.is_biconnected(G):
        continue
    counts['blocks'] += 1
    L = sides(G)
    test(G, L)
    if L and len(G) <= 6:
        B.append(G)
for i, A in enumerate(B):
    for B0 in B[i:i+5]:
        C = nx.convert_node_labels_to_integers(A)
        D = nx.convert_node_labels_to_integers(B0, first_label=len(C))
        D = nx.relabel_nodes(D, {len(C): 0})
        G = nx.compose(C, D)
        counts['glued'] += 1
        for U in sides(G):
            if 0 not in U:
                H = C if U <= C.nodes else D
                assert U <= H.nodes and exterior(H, U) == exterior(G, U)
                counts['missing'] += 1
            else:
                if len(U) == len(G)-2:
                    counts['terminal'] += 1
                    continue
                H = C if D.nodes <= U else D
                W = set(H) & U
                assert nx.is_connected(H.subgraph(W))
                assert exterior(H, W) == exterior(G, U)
                assert set(C) <= U or set(D) <= U
                counts['outer'] += 1
for k in sorted(counts):
    print(k, counts[k])
assert counts['multiple'] and counts['strict'] and counts['outer']
