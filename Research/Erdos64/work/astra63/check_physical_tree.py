"""Checks for the physical tree estimate on synthetic graphs and split trees."""
from math import ceil
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(6128540)
total = dict(cuts=0, pairs=0, levels=0, separated=0, artificial_splits=0)


def metric(G, o):
    D = dict(nx.all_pairs_shortest_path_length(G))
    f = D[o]
    ray = nx.Graph()
    pi = {}
    for i in range(max(f.values())+1):
        S = {v for v in G if f[v] >= i}
        for C in nx.connected_components(G.subgraph(S)):
            v = next(v for v in C if f[v] == i)
            ray.add_node(v)
            if i:
                h = next(x for x in G[v] if f[x] < i)
                ray.add_edge(v, pi[h])
            for u in C:
                if f[u] == i:
                    pi[u] = v
    assert nx.is_tree(ray)
    r = ceil(len(G)**.5)
    B = 0
    for i in range(r, max(f.values())+1):
        j = min(range(i-r+1, i+1), key=lambda k:sum(k-1 <= h <= k for h in f.values()))
        A = {v for v in G if f[v] < j}
        assert nx.is_connected(G.subgraph(A))
        for C in nx.connected_components(G.subgraph(set(G)-A)):
            links = [(v,w) for v in C for w in G[v] if w in A]
            assert len(set(a for pair in links for a in pair)) <= 2*len(G)/r
            cap = 0
            for (v,w),(y,b) in combinations(links, 2):
                P = nx.shortest_path(G.subgraph(C), v, y)
                Q = nx.shortest_path(G.subgraph(A), b, w)
                assert nx.is_simple_path(G, P+Q) and G.has_edge(w,v)
                assert len(P+Q) >= 3
                cap = max(cap, len(P+Q)-2)
                total["pairs"] += 1
            B = max(B,cap)
            total["cuts"] += 1
            W = [v for v in C if f[v]==i]
            for x,y in combinations(W,2):
                if pi[x]==pi[y]:
                    assert nx.shortest_path_length(G.subgraph(C),x,y) <= 2*r+cap
            total["levels"] += 1
    Tdist = dict(nx.all_pairs_shortest_path_length(ray))
    M = 0
    for v, w in combinations(G, 2):
        err = D[v][w]-Tdist[pi[v]][pi[w]]
        assert 0<=err<=2*r+B
        M = max(M,err)
    for cycle in nx.cycle_basis(G):
        m = len(cycle)
        assert any(3*min(j-i,m-j+i)>=m-6 and D[cycle[i]][cycle[j]]<=M+2
                   for i,j in combinations(range(m),2))
        total["separated"] += 1


for G in nx.graph_atlas_g():
    if len(G)>2 and nx.is_connected(G):
        metric(G, min(G,key=G.degree))
for _ in range(75):
    # A short series of high-visibility cuts.
    n = rng.randint(8, 23)
    G = nx.convert_node_labels_to_integers(nx.ladder_graph(n))
    for i in range(n-1):
        if rng.randrange(3)==0:
            G.add_edge(i, n+i+1)
    metric(G, 0)

for _ in range(500):
    B = rng.randint(24, 200)
    L = B*rng.randint(16, 60)
    a = L*rng.randint(2, 120)
    todo = [a]
    X = 0
    while todo:
        m = todo.pop()
        if m<=L:
            continue
        x = rng.randint(ceil(m/B),m//2)
        r = rng.randint(1,B*x//m)
        X += 2*r
        todo.extend([x+r,m-x+r])
        total["artificial_splits"] += 1
    assert X*L <= 16*B*a
print(total)
