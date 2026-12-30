"""Finite cut and nesting tests. NetworkX 3.x."""
from itertools import combinations
import networkx as nx
from random import Random


rng = Random(645922)


def maximal_ends(g):
    n = len(g)
    shores = set()
    tested = 0
    for k in range(1, 3):
        for cut in combinations(g, k):
            for comp in nx.connected_components(g.subgraph(set(g)-set(cut))):
                if 2*len(comp) <= n:
                    shores.add(frozenset(comp))
    # The proof requires any two such sets to have small union.
    if not shores or 4*max(map(len, shores)) > n:
        return 0, 0
    maxima = [s for s in shores if not any(s < w for w in shores)]
    for a, b in combinations(maxima, 2):
        tested += 1
        assert a.isdisjoint(b)
    return len(maxima), tested


def giant_exteriors(g, pieces):
    sets = []
    for vertices in pieces:
        assert nx.is_connected(g.subgraph(vertices))
        big = max(nx.connected_components(g.subgraph(set(g)-vertices)), key=len)
        if 2*len(big) > len(g):
            d = set(g)-big
            assert nx.is_connected(g.subgraph(d))
            sets.append(d)
    nested = 0
    for a, b in combinations(sets, 2):
        assert a <= b or b <= a or a.isdisjoint(b)
        nested += bool(a & b)
    return len(sets), nested


def main():
    pairs = blocks = checked = nests = 0
    for _ in range(250):
        graph = nx.gnp_random_graph(19, rng.uniform(0.18, 0.45), seed=rng)
        if not nx.is_connected(graph):
            continue
        a, b = maximal_ends(graph)
        blocks += a
        pairs += b
        # Connected sets use the same giant-side argument as disjoint cycles.
        nodes = list(graph)
        rng.shuffle(nodes)
        remaining = set(nodes)
        pieces = []
        for v in nodes:
            if v not in remaining:
                continue
            part = {v}
            for j in range(rng.randrange(4)):
                available = set().union(*(graph[w] for w in part)) & remaining - part
                if available:
                    part.add(rng.choice(sorted(available)))
            remaining -= part
            pieces.append(part)
        a, b = giant_exteriors(graph, pieces)
        checked += a
        nests += b
    for size in range(10, 40):
        # Disjoint actual triangles on a path, including strictly nested sides.
        chain = nx.path_graph(size)
        bank = []
        for i in range(0, size-2, 3):
            chain.add_edge(i, i+2)
            bank.append({i, i+1, i+2})
        a, b = giant_exteriors(chain, bank)
        checked += a
        nests += b
    print("maximal shores", blocks, "disjoint pairs", pairs)
    print("giant complements", checked, "nested intersections", nests)


if __name__ == "__main__":
    main()
