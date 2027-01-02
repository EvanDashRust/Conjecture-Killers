"""Run python -B shared_port_recursion_check.py with NetworkX."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(66191)


def main_block(G,labels):
    blocks = [B for B in nx.biconnected_components(G) if len(B&labels)>=3]
    assert len(blocks)==1
    return set(blocks[0])


def nesting():
    tested = 0
    for _ in range(70):
        G = nx.complete_bipartite_graph(8,8)
        old = set(G)
        Y = set(range(8))
        regions = set(range(8,16))
        for i in range(16,24):
            options = regions if i%2==0 else Y
            endpoints = rng.sample(sorted(options),rng.randint(1,2))
            G.add_edges_from((i,x) for x in endpoints)
            (Y if i%2==0 else regions).add(i)
        A = set(rng.sample(sorted(Y),1))
        B = main_block(G.subgraph(set(G)-A),old)
        for a in regions:
            if a not in B or len(G[a])>4:
                continue
            K = main_block(G.subgraph(set(G)-A-{a}),old)
            J = main_block(G.subgraph(set(G)-A-set(G[a])),old)
            assert J<=K<=B
            assert a not in J
            for C in nx.connected_components(G.subgraph(set(G)-J-A-set(G[a]))):
                assert len(set(nx.node_boundary(G,C))&J)<=1
            tested += 1
    assert tested>0
    return tested


def partial_links():
    T = nx.complete_graph(4)
    G = nx.Graph()
    poles = set(T)
    names = {}
    order = 4
    for j,(a,b) in enumerate(T.edges):
        sites = list(range(order,order+1+(j%2)))
        order += len(sites)
        path = [a,*sites,b]
        nx.add_path(G,path)
        names[(a,b)] = [(a,path[1])]
        if j in (0,3):
            G.add_edge(a,b)
            names[(a,b)].append((a,b))
    paths = [p for a,b in combinations(sorted(poles),2)
             for p in nx.all_simple_paths(T,a,b)]
    all_lifts = [p for a,b in combinations(G,2)
                 for p in nx.all_simple_paths(G,a,b)]
    tests = 0
    for bits in range(1,64):
        marked = {e for i,e in enumerate(T.edges) if (bits>>i)&1}
        actual = {e for g in marked for e in names[g]}
        def charge(path,result):
            return sum(tuple(sorted(edge)) in result
                       for edge in zip(path,path[1:]))
        X = max(charge(p,marked) for p in paths)
        for p in all_lifts:
            assert charge(p,actual)<=X+4
            a = [v for v in p if v in poles]
            if p[0] in poles and p[-1] in poles:
                assert charge(p,actual)==charge(a,marked)
            tests += 1
    return tests


def budgets():
    cases = 0
    for i in range(1,100):
        eps = F(i,100)
        gamma = eps/25
        power = F(1)
        deletes = F(0)
        steps = 0
        while power>10*gamma:
            bill = max(power,2*deletes)
            threshold = power-gamma
            visits = bill-threshold
            assert visits==gamma
            deletes = max(deletes,4*visits)
            assert deletes<eps
            power = threshold
            steps += 1
        assert max(power,2*deletes)<eps
        cases += 1
    return cases


if __name__=="__main__":
    print("Block restrictions and replacement deletions",nesting())
    print("Partial- and full-link checks",partial_links())
    print("Power recurrences",budgets())
