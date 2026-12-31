"""Finite tests of completions and the one-joint accounting. NetworkX."""
from itertools import combinations
from math import gcd

import networkx as nx


def complete_test():
    atlas = examples = drops = 0
    for core in nx.graph_atlas_g():
        if not 3 <= len(core) <= 6 or not nx.is_biconnected(core):
            continue
        g = nx.Graph()
        for i, (u, v) in enumerate(core.edges()):
            j = len(core)+2*i
            nx.add_path(g, (u, j, j+1, v))
        # Each pole path between old sites has length 0 modulo 3.
        for a, b in list(combinations(core, 2))[:2]:
            atlas += 1
            opts = {len(p)-1 for p in nx.all_simple_paths(g, a, b)}
            assert gcd(*(i-min(opts) for i in opts)) % 3 == 0
            marked = {v for v in g if g.degree(v) == 2} | {a, b}
            h = g.copy()
            h.add_edges_from(combinations(marked, 2))
            assert all(set(h[v]) == set(g[v]) for v in set(h)-marked)
            assert nx.node_connectivity(h) >= 3
            examples += len(h)
            drops += len(marked)
    return atlas, examples, drops


def decomposition():
    pairs = components = 0
    for g in nx.graph_atlas_g():
        if len(g) < 3 or not nx.is_connected(g):
            continue
        for a, b in combinations(g, 2):
            u = set(g)-{a, b}
            if not nx.is_connected(g.subgraph(u)):
                continue
            if not u & set(g[a]) or not u & set(g[b]):
                continue
            p = g.copy()
            if p.has_edge(a, b):
                p.remove_edge(a, b)
            f = nx.Graph()
            for path in nx.all_simple_paths(p, a, b):
                nx.add_path(f, path)
            assert len(f) >= 3 and f.number_of_edges() == p.subgraph(f).number_of_edges()
            pairs += 1
            for w in nx.connected_components(p.subgraph(set(p)-set(f))):
                feet = set().union(*(set(p[x]) for x in w))-w
                assert len(feet) == 1 and feet <= set(f)-{a, b}
                components += 1
    return pairs, components


print("threefold expansions, host sites, marks", *complete_test())
print("terminal pairs, hanging pieces", *decomposition())
