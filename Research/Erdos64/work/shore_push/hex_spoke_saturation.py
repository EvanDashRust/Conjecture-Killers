"""Can all the missing incidences of three ordinary hexagons about a cubic site be covered?"""
from collections import Counter
import json
import networkx as nx
from hex_overlap_atoms import cycles, hex_extensions, ring_edges, code


def seed():
    g = nx.star_graph(3)
    for i, (a, b) in enumerate(((1, 2), (2, 3), (3, 1))):
        nx.add_path(g, [a, 4+3*i, 5+3*i, 6+3*i, b])
    return g


def search(g, protected, required, counts):
    pending = sorted(v for v in required if g.degree(v) == 2)
    counts[len(pending)] += 1
    if not pending:
        return g
    # A choice with fewer possibilities suffices to disprove extendibility.
    best = None
    for v in pending:
        children = []
        for h in hex_extensions(g, {4, 8, 16}, v):
            h_rings = [ring_edges(c) for c in cycles(h, {6})]
            if any(a != b and len(a & b) >= 2 for a in protected for b in h_rings):
                continue
            children.append(h)
            if best is not None and len(children) >= len(best):
                break
        if not children:
            return None
        if best is None or len(children) < len(best):
            best = children
    best.sort(key=lambda h: sum(h.degree(v) == 2 for v in pending))
    for h in best:
        result = search(h, protected, required, counts)
        if result is not None:
            return result
    return None


if __name__ == '__main__':
    g = seed()
    visited = Counter()
    result = search(g, [ring_edges(c) for c in cycles(g, {6})], list(g), visited)
    print(json.dumps(dict(states_by_pending=dict(visited),
                          result='refuted' if result is None else 'realized',
                          witness=None if result is None else code(result),
                          edges=None if result is None else sorted(result.edges())), sort_keys=True))
