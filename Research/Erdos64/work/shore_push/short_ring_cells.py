"""Strong overlap and possible exterior attachments for triangles, pentagons and hexagons."""
from collections import defaultdict
import json
import networkx as nx
from hex_overlap_atoms import cycles, hex_extensions, insert, ring_edges, ring_edges_theta, code


SIZES = {3, 5, 6}
FORBID = {4, 8, 16}


def native(g):
    return [ring_edges(c) for c in cycles(g, SIZES)]


def strong_components(rings):
    a = nx.Graph()
    a.add_nodes_from(range(len(rings)))
    a.add_edges_from((i, j) for i, r in enumerate(rings) for j, s in enumerate(rings[:i])
                     if len(r & s) >= 2)
    return [set.union(*(rings[i] for i in chunk)) for chunk in nx.connected_components(a)]


def extensions(g, tip=None):
    for length in sorted(SIZES):
        yield from hex_extensions(g, FORBID, tip, length)


def strong_catalogue():
    layer = [nx.cycle_graph(i) for i in sorted(SIZES)]
    all_cells = []
    while layer:
        following = []
        for g in layer:
            insert(all_cells, g)
            old = ring_edges_theta(g)
            for h in extensions(g):
                new = ring_edges_theta(h)
                # All graph edges, including the newly added ones, belong to one strong cell.
                if new in strong_components(native(h)) and new != old:
                    if not any(nx.is_isomorphic(h, j) for j in all_cells if len(h) == len(j)):
                        insert(following, h)
        layer = following
    return all_cells


def outer_rims(g, tip=None):
    old = ring_edges_theta(g)
    rims = native(g)
    for h in extensions(g, tip):
        new = [r for r in native(h) if r-old]
        if all(len(r & s) <= 1 for r in new for s in rims):
            yield h, new


def profile(g):
    stable = nx.Graph()
    stable.add_nodes_from(sorted(g))
    stable.add_edges_from(g.edges())
    g = stable
    ps = {v for v, d in g.degree() if d == 2}
    touches = set()
    handles = set()
    old = ring_edges_theta(g)
    for h, new in outer_rims(g):
        touches.update(v for v in ps if h.degree(v) == 3)
        handles.update(tuple(sorted(r & old)) for r in new)
    return dict(graph=code(g), n=len(g), b=len(ps), unsupported=len(ps-touches),
                seams=sorted(handles), ports=sorted(ps))


if __name__ == '__main__':
    print(json.dumps([profile(g) for g in strong_catalogue()], sort_keys=True))
