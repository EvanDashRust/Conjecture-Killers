"""Finite accounting in shared_damaged_paths.md.
No asymptotic or numerical theorem constants are checked.
"""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

counts = Counter()
rng = Random(2001)

# Simultaneous physical stopping, with integer lengths on a path tree.
def frontier(n,threshold):
    t = nx.random_labeled_tree(n, seed=rng)
    T = nx.bfs_tree(t,0)
    order = list(nx.topological_sort(T))
    bill = {v:rng.randint(1,4) for v in T}
    total = {}
    for v in reversed(order):
        total[v] = bill[v]+sum(total[w] for w in T.successors(v))
    top,stops = set(),set()
    stack = [0]
    while stack:
        x = stack.pop()
        if total[x] <= threshold:
            stops.add(x)
            continue
        top.add(x)
        stack.extend(T.successors(x))
    assert total[0] == sum(bill[x] for x in top)+sum(total[x] for x in stops)
    h = max(nx.single_source_shortest_path_length(T,0).values())+1
    assert len(top)*threshold <= h*total[0]
    assert len(stops) <= 1+max(dict(T.out_degree()).values())*len(top)
    damaged = set(rng.sample(order, min(n,rng.randrange(1,9))))
    footprints = [{x}|nx.descendants(T,x) for x in stops]
    assert sum(map(len,footprints)) == len(set().union(*footprints))
    assert sum(bool(S&damaged) for S in footprints) <= len(damaged)
    counts["disjoint stops"] += len(stops)


for _ in range(180):
    frontier(rng.randint(20,300),rng.randrange(5,50))

# A private expansion with some sites low. Once all its poles are paid,
# every link touching an unpaid logical vertex is intact.
for _ in range(100):
    T = nx.complete_graph(rng.randrange(5,15))
    labels, expanded, exceptional, paid = set(T),nx.Graph(),set(),set()
    edges = list(T.edges)
    support = {}
    for x,y in edges:
        w = len(labels)+len(support)*6
        interior = list(range(w,w+rng.randint(0,5)))
        if interior and rng.randrange(5)==0:
            exceptional.add((x,y))
            paid.update((x,y))
        nx.add_path(expanded,[x,*interior,y])
        support[x,y] = interior
    if not exceptional:
        continue
    retained = expanded.copy()
    for edge in exceptional:
        retained.remove_nodes_from(support[edge])
    assert all(set(retained[x]) == set(expanded[x]) for x in labels-paid)
    assert all(not ({x,y}-paid) for x,y in exceptional)
    counts["charged exceptional links"] += len(exceptional)

# A closure charged once per boundary site. Compare the paths staying in
# a common block with the short-return estimate, at actual vertices.
for G in nx.graph_atlas_g():
    n = len(G)
    if n<3 or not nx.is_connected(G):
        continue
    for _ in range(2):
        U = set(rng.sample(sorted(G),rng.randint(1,n-1)))
        S = set(nx.node_boundary(G,U))
        F = G.subgraph(U|S).copy()
        F.remove_edges_from(list(F.subgraph(S).edges))
        assert all(F.degree(x)==G.degree(x) for x in U)
        assert sum(F.degree(x)<3 for x in F) <= len(S)+sum(G.degree(x)<3 for x in U)
        counts["true closures"] += 1
        for B in nx.biconnected_components(F):
            if len(B)<3:
                continue
            a,b = rng.sample(sorted(B),2)
            P = max(nx.all_simple_paths(F,a,b),key=len)
            Q = nx.shortest_path(F,a,b)
            assert set(P)<=B and set(Q)<=B
            H = sorted(P.index(x) for x in Q if x in P)
            assert len(H)>=2
            gap = max(y-x for x,y in zip(H,H[1:]))
            assert gap*(len(Q)-1)>=len(P)-1
            counts["single-block paths"] += 1
for key,val in sorted(counts.items()):
    print(key,val)
print("OK")
