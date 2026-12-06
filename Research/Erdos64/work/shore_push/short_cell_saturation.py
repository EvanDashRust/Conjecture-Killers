"""Require every bivalent site of a prescribed maximal short-cycle cell to be saturated."""
from collections import Counter
import json
from pathlib import Path
import networkx as nx
from short_ring_cells import extensions, native


def solve(g, guards, need, counts):
    pending = sorted(i for i in need if g.degree(i) == 2)
    counts[len(pending)] += 1
    if not pending:
        return g
    best = None
    for i in pending:
        opts = []
        for h in extensions(g, i):
            if any(len(a & b) >= 2 for b in native(h) if b not in guards for a in guards):
                continue
            opts.append(h)
            if best is not None and len(opts) >= len(best):
                break
        if not opts:
            return None
        if best is None or len(opts) < len(best):
            best = opts
    for h in sorted(best, key=lambda j: sum(j.degree(i) == 2 for i in pending)):
        hit = solve(h, guards, need, counts)
        if hit is not None:
            return hit
    return None


if __name__ == '__main__':
    source = Path(__file__).with_name('short_ring_cells.json')
    profiles = json.loads(source.read_text(encoding='utf-8-sig'))
    results = []
    for row in profiles:
        if row['unsupported']:
            continue
        g = nx.from_graph6_bytes(row['graph'].encode())
        counts = Counter()
        h = solve(g, native(g), list(g), counts)
        results.append(dict(graph=row['graph'], can_saturate=h is not None, states=dict(counts),
                            witness=None if h is None else sorted(sorted(e) for e in h.edges())))
    print(json.dumps(results, sort_keys=True))
