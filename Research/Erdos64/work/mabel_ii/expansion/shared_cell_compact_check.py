"""Run python -B shared_cell_compact_check.py with NetworkX."""
from itertools import combinations
from math import ceil
import networkx as nx


def coverage():
    total = groups = 0
    for dist in range(3,12):
        # A path with one extra site joined at equally spaced locations.
        # Returning through that site never lengthens the path. The path
        # distances to that site also give the stated diameter bound.
        t = 2+2*dist
        p = 1000*(t+1)*dist
        r = 100*(t+1)
        support = set(range(0,p+1,dist))
        assert p in support
        assert 2 < dist
        for i in range(r+1,p-r):
            x = i-i%dist
            assert x in support and x+dist in support
            assert 0<x<p and abs(i-x)<=r
            total += 1
        groups += len(support)//5
    print("Covered internal positions",total,"strict tree triples",groups)


def openings():
    tests = choices = 0
    for n in range(6,11):
        # Replace one arc of the interior cycle by a unit pair. Other
        # labels can have arbitrary incidences outside that opening.
        G = nx.cycle_graph(n)
        G.remove_edge(0,1)
        nx.add_path(G,[0,50,51,1])
        nx.add_path(G,[50,52,51])
        U = set(G)
        assert nx.is_biconnected(G)
        G.add_edges_from(("z",j) for j in range(n))
        for a,b in combinations(range(n),2):
            G.add_edge("x",a)
            G.add_edge("y",b)
            F = G.subgraph(U|{"x","y"})
            paths = list(nx.all_simple_paths(F,"x","y"))
            assert U<=set().union(*map(set,paths))
            opts = {len(p)-1 for p in paths if 50 in p}
            assert len(opts)==2 and max(opts)-min(opts)==1
            choices += len(opts)
            G.remove_nodes_from(["x","y"])
            tests += 1
    print("Fixed pairs",tests,"unused third-label controls",choices)


def pricing():
    for d in range(1,100):
        c = 1/d
        b = ceil(2000/(c*c))
        B = ceil(32*b)+1
        assert B <= 65000*d*d
    print("Density-to-class thresholds",99)


if __name__=="__main__":
    coverage()
    openings()
    pricing()
