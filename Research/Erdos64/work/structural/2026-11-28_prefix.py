"""Enumerate dyadic-free 2-degenerate graphs of deficit 2n-e at most D."""
import argparse
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "deps"))
import igraph


def canonical(n, edges):
    graph = igraph.Graph(n, edges)
    order = graph.canonical_permutation()
    return tuple(sorted(graph.permute_vertices(order).get_edgelist()))


def new_pairs(n, edges):
    neighbors = [set() for _ in range(n)]
    for a,b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    forbidden = {p-2 for p in [4,8,16,32,64,128] if p <= n+1}
    depth = max(forbidden, default=0)
    candidates = []
    for a in range(n):
        bad = set()
        def walk(x, visited, size):
            if size in forbidden:
                bad.add(x)
            if size == depth:
                return
            for y in neighbors[x] - visited:
                walk(y, visited | {y}, size+1)
        walk(a, {a}, 0)
        candidates.extend((a,b) for b in range(a+1,n) if b not in bad)
    return candidates


def main():
    arg = argparse.ArgumentParser()
    arg.add_argument("deficit", type=int)
    arg.add_argument("limit", type=int)
    arg.add_argument("--output", type=Path)
    args = arg.parse_args()
    layer = {()}
    results = []
    for n in range(args.limit+1):
        counts = dict(sorted(Counter(2*n-len(edges) for edges in layer).items()))
        print(n, len(layer), counts, flush=True)
        results.append([n, len(layer),counts])
        if args.output:
            args.output.write_text(json.dumps(results, indent=2))
        if not layer or n==args.limit:
            break
        next_layer = set()
        for edges in layer:
            deficit = 2*n-len(edges)
            increments = []
            if deficit+2 <= args.deficit:
                increments.append(())
            if deficit+1 <= args.deficit:
                increments.extend((v,) for v in range(n))
            increments.extend(new_pairs(n, edges))
            for vertices in increments:
                more_edges = tuple((v,n) for v in vertices)
                next_layer.add(canonical(n+1, edges+more_edges))
        layer = next_layer


if __name__=="__main__":
    main()
