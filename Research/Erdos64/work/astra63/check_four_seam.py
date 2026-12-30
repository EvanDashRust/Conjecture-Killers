"""Finite controls for four_seam.md. Python 3.10+ and NetworkX."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations

import networkx as nx


def order_check():
    checked = 0
    for m in range(1, 161):
        for S in range((3 * m + 9) // 10, m + 1):
            for z in range(m // 10 + 1):
                h = max(0, m - z - 2 * S)
                bound = S + h - z - F(5 * m, 10**6)
                assert bound > F(76 * S, 100)
                checked += 1
    print("forest-weight boundary tuples", checked)


def ports(G):
    return [i for i, d in G.degree for _ in range(3 - d)]


def reaches(G):
    exposed = set(ports(G))
    for x in G:
        reduced = G.copy()
        reduced.remove_node(x)
        if any(not (part & exposed) for part in nx.connected_components(reduced)):
            return False
    return True


def split(G, edge):
    copy = G.copy()
    copy.remove_edge(*edge)
    parts = [G.subgraph(s) for s in nx.connected_components(copy)]
    assert len(parts) == 2
    for part in parts:
        assert len(ports(part)) == 3 and reaches(part)
        check_piece(part)


def check_piece(G):
    ends = ports(G)
    assert len(ends) in (3, 4)
    if len(ends) == 4:
        for x in ends:
            if ends.count(x) >= 2:
                assert G.degree(x) == 1
                split(G, next(iter(G.edges(x))))
                return "repeated"
        bridges = nx.Graph()
        bridges.add_nodes_from(G)
        bridges.add_edges_from(nx.bridges(G))
        for x, y in combinations(ends, 2):
            if nx.has_path(bridges, x, y):
                assert G.has_edge(x, y)
                split(G, (x, y))
                return "bridge"
    for x, y in combinations(ends, 2):
        if x == y:
            continue
        lengths = {len(P) - 1 for P in nx.all_simple_paths(G, x, y)}
        assert any(a + 1 in lengths or a + 2 in lengths for a in lengths)
    return f"unsplit-{len(ends)}"


def graph_checks():
    totals = Counter()
    for G in nx.graph_atlas_g():
        if not len(G) or max(dict(G.degree).values()) > 3 or not nx.is_connected(G):
            continue
        if len(ports(G)) not in (3, 4) or not reaches(G):
            continue
        if any(len(set(G[x]) & set(G[y])) >= 2 for x, y in combinations(G, 2)):
            continue
        totals[check_piece(G)] += 1
    # Join two previously legal triangles by their single edge,
    # giving four distinct contacts and no bridge-only route across them.
    example = nx.disjoint_union(nx.cycle_graph(3), nx.cycle_graph(3))
    example.add_edge(2, 3)
    assert check_piece(example) == "unsplit-4"
    print("small square-free pieces through order seven", dict(sorted(totals.items())))
    # Exercise the bridge-only exception in a square-free degree model.
    # The two deleted-edge copies need not avoid higher dyadics.
    part = nx.petersen_graph()
    part.remove_edge(0, 1)
    bridge = nx.disjoint_union(part, part)
    bridge.add_edges_from([(0, 20), (20, 21), (21, 10)])
    assert reaches(bridge)
    assert check_piece(bridge) == "bridge"
    print("separate square-free bridge example", len(bridge), "sites")


if __name__ == "__main__":
    order_check()
    graph_checks()
