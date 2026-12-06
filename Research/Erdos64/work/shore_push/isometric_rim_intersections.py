"""Check the order and physical alternative circuit for unequal isometric rims."""
from collections import Counter
from itertools import combinations
import json

import networkx as nx
from return_gap_atlas import iso_cycles


def arc(ring, a, b, direction):
    i = ring.index(a)
    path = [a]
    while path[-1] != b:
        i = (i + direction) % len(ring)
        path.append(ring[i])
    return path


def check(smaller, larger, graph, stats):
    sites = set(smaller).intersection(larger)
    if len(sites)<2 or len(smaller)==len(larger):
        return
    if len(smaller)>len(larger):
        smaller, larger=larger,smaller
    stats["unequal_pairs_with_two_contacts"]+=1
    a,b=max(combinations(sorted(sites),2),
            key=lambda p:nx.shortest_path_length(graph,*p))
    d=nx.shortest_path_length(graph,a,b)
    inside=[]
    outside=[]
    for ring in (smaller,larger):
        arcs=[arc(ring,a,b,k) for k in (1,-1)]
        choices=[i for i,p in enumerate(arcs) if len(p)==d+1 and sites<=set(p)]
        assert choices, (ring,sites,a,b,d)
        i=choices[0]
        inside.append(arcs[i])
        outside.append(arcs[1-i])
    assert [u for u in inside[0] if u in sites]==[u for u in inside[1] if u in sites]
    assert [(i,u) for i,u in enumerate(inside[0]) if u in sites]==[
        (i,u) for i,u in enumerate(inside[1]) if u in sites]
    new=outside[0]+outside[1][-2:0:-1]
    assert len(new)==len(set(new))==len(smaller)+len(larger)-2*d
    assert all(graph.has_edge(u,v) for u,v in zip(new,new[1:]+new[:1]))
    stats["zero_gain" if len(smaller)==2*d else "positive_gain"]+=1
    stats["contacts_at_least_three"]+=int(len(sites)>=3)


if __name__=="__main__":
    counts=Counter()
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_biconnected(g):
            continue
        counts["hosts"]+=1
        for r,s in combinations(iso_cycles(g),2):
            check(r,s,g,counts)
    print(json.dumps(dict(counts),sort_keys=True))
