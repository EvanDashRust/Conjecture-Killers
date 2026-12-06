"""Exact patches in which all turns at the ends of one physical edge have length ≤6."""
from collections import defaultdict
from itertools import combinations
import json
import networkx as nx
from short_corner_cells import turn_map, insert_bucket
from short_ring_cells import FORBID, native, extensions
from hex_overlap_atoms import cycles, code
from short_turn_completion import through


def complete(g,v):
    if g.degree(v)==3:
        hosts=[g]
    else:
        hosts=[]
        for w in range(len(g)+1):
            if w==v or (w in g and (g.degree(w)==3 or g.has_edge(v,w))):
                continue
            h=g.copy()
            h.add_edge(v,w)
            if next(cycles(h,FORBID),None) is None:
                hosts.append(h)
    for h in hosts:
        layer=[h]
        for a,b in combinations(sorted(h[v]),2):
            nxt=[]
            for j in layer:
                if (a,b) in turn_map(native(j))[v]:
                    nxt.append(j)
                else:
                    nxt.extend(through(j,(a,v,b)))
            layer=nxt
        yield from layer


if __name__=='__main__':
    start=nx.star_graph(3)
    accepted=defaultdict(list)
    full=0
    for g in complete(start,0):
        for h in complete(g,1):
            if not insert_bucket(accepted,h):
                continue
            full+=1
    live=[]
    for batch in accepted.values():
        for g in batch:
            if all(next(extensions(g,v),None) is not None for v,d in g.degree() if d==2):
                live.append(code(g))
    print(json.dumps(dict(isomorphism_types=full, locally_repairable=live)))
