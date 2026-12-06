"""Test small cubic neighborhoods of an edge on a triangle or pentagon but on no hexagon."""
import argparse
from collections import Counter
import json
import networkx as nx
from short_ring_cells import extensions, native


def solve(g, seeds, radius, counts):
    zone = nx.multi_source_dijkstra_path_length(g, seeds, cutoff=radius)
    pending = sorted((v for v in zone if g.degree(v) == 2), key=lambda v: (zone[v], v))
    counts[len(g)] += 1
    if not pending:
        return g
    # Use one closest deficient site. Every eligible completion must repair this site.
    best = []
    for h in extensions(g, pending[0]):
        if not any(len(c) == 6 and (0, 1) in c for c in native(h)):
            best.append(h)
    for h in sorted(best, key=lambda j: (sum(j.degree(i) == 2 for i in pending),len(j))):
        witness = solve(h, seeds, radius, counts)
        if witness is not None:
            return witness
    return None


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('length', type=int, choices=(3, 5))
    p.add_argument('radius', type=int)
    args = p.parse_args()
    visits = Counter()
    witness = solve(nx.cycle_graph(args.length), [0, 1], args.radius, visits)
    print(json.dumps(dict(length=args.length, radius=args.radius, states=sum(visits.values()),
                          witness=None if witness is None else sorted(sorted(e) for e in witness.edges())),
                     sort_keys=True))
