"""Finite checks of the graph-theoretic bookkeeping in shared_compact_load."""
from collections import Counter
from random import Random
import networkx as nx

rng = Random(1085)
counts = Counter()

for graph in nx.graph_atlas_g():
    if not (3 <= len(graph) <= 7) or not nx.is_connected(graph):
        continue
    z = {x for x,w in graph.degree if w < 3}
    credit = 0
    for B in nx.biconnected_components(graph):
        if len(B) < 3:
            continue
        sub = graph.subgraph(B)
        low = {x for x,w in sub.degree if w < 3}
        spare = 0
        for U in nx.connected_components(graph.subgraph(set(graph)-B)):
            joint, = nx.node_boundary(graph,U)
            if joint in low-z and not U & z:
                spare += 1
        assert len(low) <= len(z)+spare
        counts["block counts"] += 1
        s,t = rng.sample(sorted(B),2)
        choices = list(nx.all_simple_paths(graph,s,t))
        long,short = max(choices,key=len),min(choices,key=len)
        assert set(long) <= B and set(short) <= B
        hits = [i for i,v in enumerate(long) if v in short]
        a,b = max(zip(hits,hits[1:]), key=lambda p:p[1]-p[0])
        assert (b-a)*(len(short)-1) >= len(long)-1
        if b-a>=2:
            i,j = short.index(long[a]), short.index(long[b])
            flank = short[min(i,j)+1:max(i,j)]
            cycle = long[a:b+1] + (flank[::-1] if i<j else flank)
            assert len(cycle) == len(set(cycle))
            assert all(graph.has_edge(u,v) for u,v in zip(cycle,cycle[1:]+cycle[:1]))
            counts["simple cycles"] += 1
    tree = nx.dfs_tree(graph, source=0)
    x = min(graph,key=lambda i:max(len(c) for c in nx.connected_components(
        tree.to_undirected().subgraph(set(graph)-{i}))))
    S = set(nx.shortest_path(tree,0,x))
    for C in nx.connected_components(graph.subgraph(set(graph)-S)):
        assert 2*len(C) <= len(graph)
    counts["centroid cuts"] += 1

for key,val in sorted(counts.items()):
    print(key,val)
print("OK")
