"""Finite controls for shared_full_receiver, separate from the analytic inputs."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(27091)
counts = Counter()


def forest_test(n):
    tree = nx.bfs_tree(nx.random_labeled_tree(n, seed=rng), 0)
    arrivals = {u: rng.randrange(10) if u else 0 for u in tree}
    total = sum(arrivals.values())
    original = tree.copy()
    height = nx.single_source_shortest_path_length(tree, 0)
    used = set()
    for u in sorted(tree, key=height.get, reverse=True):
        cutoff = 20
        part = {u} | nx.descendants(tree, u)
        m = sum(arrivals[w] for w in part)
        if m < cutoff and u:
            continue
        used_here = set()
        outgoing = 0
        for v in tree.successors(u):
            child = {v} | nx.descendants(tree, v)
            k = sum(arrivals[w] for w in child)
            assert k < cutoff
            if k:
                outgoing += 1
                w = next(w for w in child if arrivals[w])
                path = nx.shortest_path(original, u, w)
                assert not used_here.intersection(path[1:])
                used_here.update(path[1:])
        assert m <= cutoff*(arrivals[u]+outgoing)
        assert not (part & used)
        used.update(part)
        tree.remove_nodes_from(part)
        counts["pruned arrivals"] += m
        counts["private choices"] += arrivals[u]+outgoing
        total -= m
    assert not total and len(used) == n


def closing_test(n):
    g = nx.path_graph(n)
    for _ in range(n//2):
        i,j = sorted(rng.sample(range(n), 2))
        g.add_edge(i,j)
    keep = set(rng.sample(range(n), n//2))
    short = nx.shortest_path(g, 0, n-1)
    hits = sorted(short)
    rank = {u:i for i,u in enumerate(short)}
    candidates = []
    for a,b in zip(hits, hits[1:]):
        positions = keep.intersection(range(a+1,b))
        candidates.append(len(positions))
        if not positions:
            continue
        i,j = sorted([rank[a],rank[b]])
        restore = short[i:j+1]
        if restore[0] != b:
            restore = restore[::-1]
        order = list(range(a,b+1))+restore[1:-1]
        assert len(set(order)) == len(order)
        assert positions <= set(order) and all(g.has_edge(x,y) for x,y in zip(order, order[1:]+order[:1]))
        counts["simple closures"] += 1
        if rank[a] > rank[b]:
            counts["reversed returns"] += 1
    assert sum(candidates) == len(keep-set(short))
    assert max(candidates)*max(1,len(short)-1) >= len(keep)-len(short)


def hub_test(n):
    # A real core cycle, and at each gate either a direct edge or a
    # pendant graph with two contacts and at most two terminal incidences.
    g = nx.cycle_graph(n)
    apex = n
    off = set()
    for w in range(n):
        if rng.randrange(2):
            g.add_edge(w,apex)
            continue
        x,y,z = range(len(g)+1, len(g)+4)
        nx.add_cycle(g, [x,y,z])
        g.add_edges_from([(w,x), (w,y), (z,apex), (x,apex)])
        off.update((x,y,z))
    root = set(range(n))
    for cycle in list(nx.simple_cycles(g, length_bound=6))[:160]:
        if apex in cycle:
            j = cycle.index(apex)
            path = cycle[j+1:]+cycle[:j]
            ix = [i for i,v in enumerate(path) if v in root]
            if ix:
                assert ix == list(range(min(ix), max(ix)+1))
                counts["core intervals"] += 1
        elif not set(cycle) <= root:
            assert len(set(cycle)&root) <= 1
            counts["confined cycles"] += 1
    for A in nx.connected_components(g.subgraph(off)):
        W = set(nx.node_boundary(g,A))
        assert W == {apex, next(iter(W-{apex}))}
        assert len(set(g[apex])&A) <= 2
        counts["two-incidence branches"] += 1


for _ in range(130):
    forest_test(rng.randrange(15, 120))
    closing_test(rng.randrange(24, 125))
    hub_test(rng.randrange(7, 19))
assert min(counts.values()) > 0 and counts["reversed returns"]
for key,val in sorted(counts.items()):
    print(key,val)
print("OK")
