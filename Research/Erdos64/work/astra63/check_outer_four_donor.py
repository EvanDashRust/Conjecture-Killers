"""Rigid-node geometry in outer_four_donor.md. NetworkX, assertions enabled."""

from collections import Counter
from itertools import combinations

import networkx as nx


def check(G, a, b):
    # Enumerate the proper three-edge shores through ab.
    I = set(G) - {a, b}
    cuts = []
    for n in range(1, len(I)):
        for sub in combinations(I, n):
            U = set(sub) | {a}
            if nx.cut_size(G, U) == 3:
                cuts.append(U)

    def band(v):
        return {w for w in I if all((w in S) == (v in S) for S in cuts)}

    J = G.copy()
    J.remove_edge(a, b)
    for P in nx.all_simple_paths(J, a, b, cutoff=4):
        internal = P[1:-1]
        if len(internal) == 3 and any(
            internal[i + 1] in band(internal[i]) for i in range(2)
        ):
            continue
        if len(internal) == 2 and internal[1] in band(internal[0]):
            # An internal link costs at least two. Only one such link fits.
            u, w = internal
            assert not cuts and band(u) == I
            if not (set(G[u]) | set(G[w])) - {u, w, a, b}:
                assert I == {u, w} and G.has_edge(u, b)
                counts["internal, opposite pole"] += 1
            else:
                counts["internal, fresh neighbor"] += 1
        else:
            for v in internal:
                assert set(G[v]) & band(v) - set(P)
            counts["internal skeleton site"] += 1
            if len(internal) == 1:
                (v,) = internal
                assert not cuts
                (r,) = set(J[a]) - {v}
                assert (set(G[r]) & I - {v}) or G.has_edge(r, b)
                counts["one inner skeleton site"] += 1


if __name__ == "__main__":
    assert __debug__
    counts = Counter()
    for G in nx.graph_atlas_g():
        if (
            len(G) < 4
            or min(dict(G.degree()).values()) < 3
            or nx.node_connectivity(G) < 3
        ):
            continue
        for a, b in G.edges():
            if G.degree(a) == G.degree(b) == 3:
                check(G, a, b)
                check(G, b, a)
    print("Simple rigid skeletons through order seven, oriented traces by test")
    for k, v in sorted(counts.items()):
        print(k, v)
