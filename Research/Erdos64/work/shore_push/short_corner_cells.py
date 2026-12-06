"""Explore short-ring regions joined by a two-edge overlap or a filled three-way corner."""
import argparse
from collections import defaultdict
from itertools import combinations
import json
import networkx as nx
from short_ring_cells import extensions, native, SIZES, strong_components
from short_turn_completion import through
from hex_overlap_atoms import ring_edges_theta, code


def turn_map(rings):
    turns = defaultdict(lambda: defaultdict(list))
    for i, r in enumerate(rings):
        nbrs = defaultdict(list)
        for u,v in r:
            nbrs[u].append(v)
            nbrs[v].append(u)
        for v, sides in nbrs.items():
            turns[v][tuple(sorted(sides))].append(i)
    return turns


def one_cell(g):
    rings = native(g)
    base = strong_components(rings)
    q = nx.Graph()
    q.add_nodes_from(range(len(base)))
    turns = turn_map(rings)
    for v, pairs in turns.items():
        if len(pairs) == 3:
            hit = [i for i, a in enumerate(base) if any(v in e for e in a)]
            q.add_edges_from(combinations(hit,2))
    # Include a possible accidental short ring all of whose edges are already represented.
    return any(set.union(*(base[i] for i in chunk)) == ring_edges_theta(g)
               for chunk in nx.connected_components(q))


def next_cells(g):
    for h in extensions(g):
        if one_cell(h):
            yield h
            continue
        turns = turn_map(native(h))
        old = turn_map(native(g))
        for v in g:
            if len(turns[v]) != 2 or len(turns[v]) <= len(old[v]) or h.degree(v) != 3:
                continue
            x,y = next(iter(set(combinations(sorted(h[v]),2))-turns[v].keys()))
            for j in through(h,(x,v,y)):
                if j.number_of_edges()>h.number_of_edges() and one_cell(j):
                    yield j


def insert_bucket(buckets,g):
    key=(len(g),g.number_of_edges(),tuple(sorted(map(len,native(g)))))
    if any(nx.is_isomorphic(g,h) for h in buckets[key]):
        return False
    buckets[key].append(g)
    return True


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('depth',type=int)
    p.add_argument('--require-local-repair',action='store_true')
    args=p.parse_args()
    known=defaultdict(list)
    layer=[nx.cycle_graph(i) for i in sorted(SIZES)]
    for g in layer:
        insert_bucket(known,g)
    for depth in range(args.depth+1):
        print(json.dumps(dict(depth=depth,cells=[code(g) for g in layer])),flush=True)
        if not layer or depth==args.depth:
            break
        nxt=[]
        for g in layer:
            for h in next_cells(g):
                if insert_bucket(known,h):
                    if not args.require_local_repair or all(
                        next(extensions(h,v),None) is not None
                        for v,d in h.degree() if d==2
                    ):
                        nxt.append(h)
        layer=nxt
