"""Run python -B shared_port_linear_check.py with NetworkX."""
from fractions import Fraction
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(207101)


def root_graph(n):
    G = nx.Graph()
    G.add_nodes_from(range(n))
    q = 2*(2*n-1).bit_length()
    pairs = sorted((rng.randint(1,2000),a,b)
                   for a,b in combinations(G,2)
                   if rng.randrange(3))
    for wt,a,b in pairs:
        if b not in nx.single_source_shortest_path_length(G,a,cutoff=q):
            G.add_edge(a,b,weight=wt)
    ds = dict(nx.all_pairs_dijkstra_path_length(G))
    for wt,a,b in pairs:
        assert ds[a][b]<=q*wt
    assert G.number_of_edges()<=2*n
    return len(pairs),G.number_of_edges()


def check_dfs(G):
    T = nx.dfs_tree(G,source=next(iter(G)))
    w = {u:rng.randint(1,500) for u in G}
    bags = {}
    tested = 0
    for x in G:
        up,down = nx.ancestors(T,x),nx.descendants(T,x)|{x}
        B = {x}|{a for a in up if down&set(G[a])}
        bags[x]=B
        if len(B)>2:
            a = min(B,key=lambda u:len(nx.ancestors(T,u)))
            y = min(down&set(G[a]))
            P = nx.shortest_path(T,a,y)
            assert len(P)>=3 and B<=set(P)
            assert G.has_edge(y,a)
            assert sum(w[t] for t in P)>=sum(w[t] for t in B)
            tested += 1
    for a,b in G.edges:
        assert any(a in B and b in B for B in bags.values())
    for x in G:
        assert nx.is_weakly_connected(T.subgraph({v for v in bags if x in bags[v]}))
    return tested


def prices():
    tested = 0
    for i in range(21):
        r = Fraction(i,25)
        for j in range(i+1,26):
            h = Fraction(j,25)
            gamma = (h-r)/25
            scale = Fraction(1)
            deleted = r
            while scale>r+6*gamma:
                cap = max(scale,deleted,r)
                visits = cap-(scale-gamma)
                assert visits==gamma
                deleted = max(deleted,r+4*visits)
                assert deleted<h
                scale -= gamma
            assert max(scale,deleted)<h
            tested += 1
    return tested


if __name__=="__main__":
    data = [root_graph(n) for n in range(2,100,3)]
    print("Roots tests, pairs and retained",len(data),*map(sum,zip(*data)))
    graphs = [G for G in nx.graph_atlas_g() if len(G)>1 and nx.is_connected(G)]
    print("DFS trees and nontrivial bags",len(graphs),sum(map(check_dfs,graphs)))
    print("Weighted exponent budgets",prices())
