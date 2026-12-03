"""Complete ears through a deficient site of a rooted graph with a bounded menu.

The starting path is a longest required simple s-t path. All vertices other
than the two terminals need degree at least three; terminals need degree two.
An exhaustive rejection is valid when the unknown shore capped by st is
2-connected. A live leaf at a search limit is reported separately.
"""

import argparse
from collections import Counter
import json


def path_lengths(adj, start, end, unavailable=0):
    if (1 << start | 1 << end) & unavailable:
        return set()
    lengths = set()
    pending = [(start, unavailable | 1 << start, 0)]
    while pending:
        v, used, length = pending.pop()
        if v == end:
            lengths.add(length)
            continue
        choices = adj[v] & ~used
        while choices:
            bit = choices & -choices
            choices ^= bit
            pending.append((bit.bit_length()-1, used | bit, length+1))
    return lengths


def outside_costs(adj, first, second, t):
    """Lengths of pairs of disjoint paths 0--first and second--t."""
    if second == 0 or first == t:
        return set()
    result = set()
    pending = [(0, 1, 0)]
    while pending:
        v, used, length = pending.pop()
        if v == first:
            result.update(length+d for d in path_lengths(adj, second, t, used))
            continue
        bits = adj[v] & ~(used | 1 << second | 1 << t)
        while bits:
            bit = bits & -bits
            bits ^= bit
            pending.append((bit.bit_length()-1, used | bit, length+1))
    return result


def is_dyadic(x):
    return x >= 4 and x & (x-1) == 0


def add_ear(adj, u, v, length):
    g = list(adj) + [0]*(length-1)
    chain = [u, *range(len(adj), len(g)), v]
    for i, j in zip(chain, chain[1:]):
        g[i] |= 1 << j
        g[j] |= 1 << i
    return tuple(g)


def available(adj, u, t, menu, pair_cache):
    candidates = []
    for v in range(len(adj)):
        if u == v or (v in (0, t) and adj[v].bit_count() >= 2):
            continue
        pair = tuple(sorted((u,v)))
        if pair not in pair_cache:
            outside = outside_costs(adj, u, v, t) | outside_costs(adj, v, u, t)
            assert outside, (pair, adj)
            poss = {a-min(outside) for a in menu if a > min(outside)}
            if adj[u] & (1 << v):
                poss.discard(1)
            poss = {k for k in poss if all(k+d in menu for d in outside)}
            if poss:
                old_paths = path_lengths(adj, u, v)
                poss = {k for k in poss if all(not is_dyadic(k+d) for d in old_paths)}
            pair_cache[pair] = sorted(poss)
        candidates.extend((u,v,k) for k in pair_cache[pair])
    return candidates


def search(menu, max_depth, node_limit):
    t = max(menu)
    start = tuple((1 << (i-1) if i else 0) | (1 << (i+1) if i<t else 0)
                  for i in range(t+1))
    counts = Counter()
    depths = Counter()
    first_open = None
    root_options = {}
    def visit(adj, history):
        nonlocal first_open
        if counts['nodes'] >= node_limit:
            counts['budget_leaves'] += 1
            return
        counts['nodes'] += 1
        depths[len(history)] += 1
        if counts['saturated']:
            counts['after_witness'] += 1
            return
        pair_cache = {}
        best = None
        for v in range(len(adj)):
            required = 2 if v in (0,t) else 3
            if adj[v].bit_count() >= required:
                continue
            opts = available(adj, v, t, menu, pair_cache)
            if not history:
                root_options[v] = opts
            if best is None or len(opts) < len(best):
                best = opts
            if not best and history:
                break
        if best is None:
            counts['saturated'] += 1
            first_open = {'kind':'saturated','ears':history,'spectrum':sorted(path_lengths(adj,0,t))}
        elif not best:
            counts['contradictions'] += 1
        elif len(history) >= max_depth:
            counts['depth_leaves'] += 1
            if first_open is None:
                first_open = {'kind':'open','ears':history,'next':best}
        else:
            for ear in best:
                visit(add_ear(adj,*ear), history+[ear])
    visit(start, [])
    return {'menu':sorted(menu), 'longest_path':t, 'counts':dict(counts),
            'nodes_by_depth':dict(sorted(depths.items())), 'first_open':first_open,
            'root_options':root_options}


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--menu',nargs='+',type=int,default=[4,7,8,9,10,14])
    p.add_argument('--depth',type=int,default=4)
    p.add_argument('--nodes',type=int,default=500)
    p.add_argument('--root-options',action='store_true')
    args=p.parse_args()
    report=search(set(args.menu),args.depth,args.nodes)
    if not args.root_options:
        del report['root_options']
    print(json.dumps(report,indent=2))
