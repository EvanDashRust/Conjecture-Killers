"""Check splitting at entire colored blocks and localizing label uses."""
from random import Random
from itertools import combinations
from collections import Counter

import networkx as nx

R = Random(46220)
S = Counter()


def e(a,b):
    return tuple(sorted((a,b)))


def run(g):
    C = [set(e(x,y) for x,y in edges) for edges in nx.biconnected_component_edges(g)]
    G = {e(x,y) for x,y in g.edges if not R.randrange(3)}
    selected = [a for a in C if a & G]
    F = g.copy()
    for a in selected:
        F.remove_edges_from(a)
    pieces = list(nx.connected_components(F))
    I = nx.Graph()
    I.add_nodes_from(range(len(pieces)))
    for j,a in enumerate(selected):
        sites = {x for uv in a for x in uv}
        for i,p in enumerate(pieces):
            assert len(sites&p)<=1
            if sites&p:
                I.add_edge(i,len(pieces)+j)
    assert nx.is_tree(I)
    for x,y in combinations(g,2):
        if any(x in p and y in p for p in pieces):
            continue
        assert any({e(a,b) for a,b in zip(path,path[1:])} & G
                   for path in nx.all_simple_paths(g,x,y))
        S["separate terminal pairs"] += 1
    active = set(R.sample(range(len(pieces)),R.randrange(1,len(pieces)+1)))
    J = I.copy()
    while True:
        gone = [v for v in J if J.degree(v)<=1 and v not in active]
        if not gone:
            break
        J.remove_nodes_from(gone)
    assert sum(J.degree(x) for x in active)<=2*len(active)+3*sum(J.degree(x)<=1 for x in J)
    S["colored splits"] += 1


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for g in nx.graph_atlas_g():
        if len(g)>=2 and nx.is_connected(g):
            run(g)
            run(g)
    print(dict(S))
    print("Block contraction, separated terminals and tree-degree charge passed")
