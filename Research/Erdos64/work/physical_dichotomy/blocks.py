"""Find two-port pieces for a ring whose specified maximum cut has no dyadic.

An input line is one connected simple cubic graph in graph6. Delete one edge.
We require the remaining physical graph to be triangle- and square-free.
For each distinct optimum of this two-port graph, test the crossing cycles and
enumerate simple crossing port-to-port paths. Interchangeable labels need not
be removed. Search for a profile with (longest+1) < 2*(shortest+1).
"""
from collections import Counter
from itertools import combinations
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def graph6(line):
    data = [ord(c) - 63 for c in line.strip()]
    n = data[0]
    assert n < 63
    bits = [(b >> i) & 1 for b in data[1:] for i in reversed(range(6))]
    return n, [(a,b) for (b,a), bit in zip(((b,a) for b in range(n) for a in range(b)), bits) if bit]


def cycles_paths(n, edges, ports=None):
    adjacency = [[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        adjacency[u].append((v,i))
        adjacency[v].append((u,i))
    if ports is not None:
        a,b = ports
        def paths(v, used, route):
            if v == b:
                yield route
                return
            for w,i in adjacency[v]:
                if not used >> w & 1:
                    yield from paths(w, used | 1 << w, route | 1 << i)
        yield from paths(a, 1 << a, 0)
        return
    for root in range(n):
        def dfs(v, first, used, route):
            for w,i in adjacency[v]:
                if w == root and first < v:
                    yield route | 1 << i
                elif w > root and not used >> w & 1:
                    yield from dfs(w, first, used | 1 << w, route | 1 << i)
        for w,i in adjacency[root]:
            if w > root:
                yield from dfs(w,w,1 << root | 1 << w,1 << i)


def dyadic(k):
    return k >= 4 and k & (k-1) == 0


def cut_table(n, edges):
    """All vertex colors modulo complementation, in binary reflected Gray order."""
    incidence = [0]*n
    for i,(a,b) in enumerate(edges):
        incidence[a] |= 1 << i
        incidence[b] |= 1 << i
    defects = (1 << len(edges))-1
    yield defects, 0
    for t in range(1, 1 << (n-1)):
        defects ^= incidence[(t & -t).bit_length()-1]
        yield defects, t ^ (t >> 1)


def analyze(n, es, source, results, stats):
    cycles = list(cycles_paths(n,es))
    forbidden = [m for m in cycles if m.bit_count() in (3,4)]
    eligible = (1 << len(es))-1
    for m in forbidden:
        eligible &= m
    if not eligible:
        return
    cuts = list(cut_table(n,es))
    opt = min(m.bit_count() for m,c in cuts)
    near = [(m,c) for m,c in cuts if m.bit_count() <= opt+1]
    ds = [m for m in cycles if dyadic(m.bit_count())]
    for e,link in enumerate(es):
        if not eligible >> e & 1:
            continue
        bit = 1 << e
        candidates = [(m & ~bit,c) for m,c in near]
        best = min(m.bit_count() for m,c in candidates)
        ds0 = [m for m in ds if not m & bit]
        p0 = None
        stats['eligible_deletions'] += 1
        observed = set()
        for m,c in candidates:
            if m.bit_count()!=best or any(not d & m for d in ds0):
                continue
            stats['hard_piece_colorings'] += 1
            if p0 is None:
                p0 = [p for p in cycles_paths(n,es,link) if not p & bit]
            p = tuple(sorted({x.bit_count() for x in p0 if not x & m}))
            if not p:
                continue
            defects_on_cycles = min(((d & m).bit_count() for d in ds0), default=None)
            signature = (p,best,defects_on_cycles)
            if signature in observed:
                continue
            observed.add(signature)
            stats['hard_profiles'] += 1
            if p[-1]+1 < 2*(p[0]+1):
                stats['narrow_profiles'] += 1
            key = str(signature)
            if key not in results:
                results[key] = dict(source=source, n=n, full_edges=es, removed=e, coloring=c,
                                    minimum_defects=best, crossing_paths=p,
                                    minimum_dyadic_defects=defects_on_cycles)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='+')
    parser.add_argument('--file', default='blocks.json')
    parser.add_argument('--limit', type=int, default=None)
    args = parser.parse_args()
    stats, results = Counter(), {}
    for n in args.orders:
        lines = (HERE.parent/'reviewer'/f'cub{n:02}.g6').read_text().splitlines()
        for index,line in enumerate(lines[:args.limit]):
            size,es = graph6(line)
            analyze(size,es,[n,index,line],results,stats)
        print(n,dict(stats),len(results),'distinct profiles',flush=True)
        (HERE/args.file).write_text(json.dumps(dict(stats=stats,profiles=list(results.values())),indent=1)+'\n')


if __name__ == '__main__':
    main()
