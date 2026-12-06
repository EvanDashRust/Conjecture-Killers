"""Complete the three physical turns at one cubic vertex using rings of length 3,5,6."""
from collections import Counter
from itertools import combinations
import json
import networkx as nx
from short_ring_cells import SIZES, FORBID, native
from hex_overlap_atoms import cycles, ring_edges, ring_edges_theta, insert, code


def through(g, turn):
    old = ring_edges_theta(g)
    n = len(g)
    seen = set()
    for length in sorted(SIZES):
        stack = [(list(turn), n)]
        while stack:
            p, fresh = stack.pop()
            if len(p) == length:
                add = frozenset(ring_edges(p)-old)
                if add in seen:
                    continue
                seen.add(add)
                degrees = Counter(i for edge in add for i in edge)
                if any((g.degree(i) if i<n else 0)+d>3 for i,d in degrees.items()):
                    continue
                h = g.copy()
                h.add_edges_from(add)
                if next(cycles(h, FORBID), None) is None:
                    yield h
                continue
            u = p[-1]
            for v in range(fresh+1):
                if v in p:
                    continue
                if v<n and u<n and g.has_edge(u,v):
                    stack.append((p+[v],fresh))
                elif (u>=n or g.degree(u)<3) and (v>=n or g.degree(v)<3):
                    stack.append((p+[v],fresh+int(v==fresh)))


def seeds():
    current = [nx.star_graph(3)]
    for v,w in combinations((1,2,3),2):
        nxt = []
        for g in current:
            # Preserve the original tips during partial completions.
            nxt.extend(through(g,(v,0,w)))
        current=nxt
    reps=[]
    for g in current:
        insert(reps,g)
    return reps


if __name__=='__main__':
    reps=seeds()
    print(json.dumps([dict(graph=code(g), n=len(g), b=sum(d==2 for _,d in g.degree()),
                           ring_lengths=sorted(map(len,native(g)))) for g in reps]))
