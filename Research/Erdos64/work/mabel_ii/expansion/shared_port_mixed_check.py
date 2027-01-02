"""Run python -B shared_port_mixed_check.py with NetworkX."""
from fractions import Fraction
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(271707)


def shortest_witness(G):
    cycle = max(nx.simple_cycles(G),key=len)
    c = len(cycle)
    tests = 0
    for a,b in combinations(G,2):
        paths = sorted(nx.all_simple_paths(G,a,b),key=len)
        edge_set = list(map(frozenset,G.edges))
        paths_sets = [set(frozenset(t) for t in zip(p,p[1:])) for p in paths]
        for v in G:
            p = next(p for p in paths if v in p)
            assert len(p)-1<=3*c
            tests += 1
        for e in edge_set:
            p = next(p for p,E in zip(paths,paths_sets) if e in E)
            assert len(p)-1<=3*c
            tests += 1
        e = frozenset(cycle[:2])
        q = next(p for p,E in zip(paths,paths_sets) if e in E)
        i = next(i for i,v in enumerate(q) if v in cycle)
        j = max(i for i,v in enumerate(q) if v in cycle)
        assert i<j
        arc = cycle[cycle.index(q[i]):] + cycle[:cycle.index(q[i])]
        k = arc.index(q[j])
        A = max([arc[:k+1], [arc[0]]+arc[k:][::-1]],key=len)
        P = q[:i]+A+q[j+1:]
        assert nx.is_simple_path(G,P)
        assert P[0]==a and P[-1]==b
        assert c<=2*(len(P)-1)<=8*c
        tests += 1
    return tests


def price_gain():
    tests = 0
    for W in range(2,16):
        for _ in range(50):
            terms = [(rng.randrange(1,W),rng.randint(1,W))
                     for _ in range(rng.randint(W,3*W))]
            sums = {0}
            baseline = sum(u for u,l in terms)
            guarantee = W+sum(max(l-u,0) for u,l in terms[W:])
            for u,l in terms:
                sums = {x+y for x in sums for y in [u,u+1,l]}
            assert set(range(baseline,baseline+guarantee+1))<=sums
            tests += 1
    return tests


def exponents():
    tests = 0
    for power in (4,16):
        for r in range(0,100//power+1):
            for gap in range(1,100-power*r+1):
                x = Fraction(r,100)
                eps = Fraction(gap,200)
                delta = x+eps/power
                old = power*x+2*eps
                assert x<delta and power*delta<old
                tests += 1
    return tests


if __name__=="__main__":
    graphs = [G for G in nx.graph_atlas_g()
              if 3<=len(G)<=6 and nx.is_biconnected(G)]
    print("Graphs and enforced passages",len(graphs),sum(map(shortest_witness,graphs)))
    print("Overlapping sum interval cases",price_gain())
    print("Fourth and sixteenth power margins",exponents())
