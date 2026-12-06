"""Classify overlaps in at least two edges, with no girth assumption, and verify the X ports."""
from collections import Counter
import json
import networkx as nx
from hex_overlap_atoms import cycles, hex_extensions, insert, ring_edges, ring_edges_theta


CODES = ['EhEG', 'GhEI?S', 'GheGaC', 'FhEYO', 'FhEZ?', 'IhEM?S@@G']


def graph(word):
    return nx.from_graph6_bytes(word.encode())


def classify(g):
    return next(w for w in CODES if nx.is_isomorphic(g, graph(w)))


def excess_rims(g, h):
    old = ring_edges_theta(g)
    return [ring_edges(c) for c in cycles(h, {6}) if ring_edges(c) - old]


def main():
    current = [nx.cycle_graph(6)]
    levels = []
    while current:
        levels.append(sorted(classify(g) for g in current))
        following = []
        for g in current:
            old = [ring_edges(c) for c in cycles(g, {6})]
            for h in hex_extensions(g, {4, 8, 16}):
                if any(len(r & a) >= 2 for r in excess_rims(g, h) for a in old):
                    insert(following, h)
        current = following
    assert levels == [[CODES[0]], sorted(CODES[1:5]), [CODES[5]]]
    for word in CODES[3:5]:
        assert not list(hex_extensions(graph(word), {4, 8, 16}))
    a = graph(CODES[2])
    forced = list(hex_extensions(a, {4, 8, 16}, 5))
    assert forced and all(classify(f) == CODES[5] for f in forced)
    for f in forced:
        rims = [ring_edges(c) for c in cycles(f, {6})]
        component = nx.Graph()
        component.add_nodes_from(range(len(rims)))
        component.add_edges_from((j, i) for j, r in enumerate(rims) for i, s in enumerate(rims[:j])
                                 if len(r & s) >= 2)
        assert nx.is_connected(component)
    x = graph(CODES[5])
    ext = list(hex_extensions(x, {4, 8, 16}))
    seams = set()
    for h in ext:
        for r in excess_rims(x, h):
            old = r & ring_edges_theta(x)
            assert len(old) == 1
            seams.update(old)
    assert seams == {(2, 3), (8, 9)}
    inside = x.copy()
    inside.remove_edges_from(seams)
    port_table = {}
    for p in (2, 3):
        for q in (8, 9):
            # The two unused tips must not be visited: otherwise a neighboring seam may reuse them.
            private = inside.copy()
            private.remove_nodes_from({2, 3, 8, 9} - {p, q})
            vals = sorted({len(path)-1 for path in nx.all_simple_paths(private, p, q)})
            assert vals == ([4, 5, 6, 7] if p == 2 else [3, 6, 7])
            port_table[f'{p}-{q}'] = vals
    for u, v in seams:
        f = x.copy()
        f.remove_edge(u, v)
        assert any(len(path) == 9 for path in nx.all_simple_paths(f, u, v))
    for w in CODES:
        assert nx.diameter(graph(w)) <= 4
    print(json.dumps(dict(strong_levels=levels, a_repairs_at_site5=len(forced),
                          x_ports=sorted(seams), private_lengths=port_table,
                          x_has_eight_edge_return_at_both_seams=True), sort_keys=True))


if __name__ == '__main__':
    main()
