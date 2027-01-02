"""Finite admissions for the physical volume and first-wave location tests."""
from itertools import combinations
from math import ceil, log

import networkx as nx


def balance():
    ncases = 0
    for ell in [2, 3, 4, 7, 15, 32, 101, 1999, 10**6, 10**12]:
        for z in [0, 1, 5, 100, 10**3, 10**9, 10**130]:
            w = log(2 + ell + z)
            if w >= ell:
                q = r = ell + 1
            else:
                q = ceil((ell*w*w)**(1/3)) + 2
                r = ceil((ell*ell*w)**(1/3)) + 2
            assert 3 <= q <= r <= ell + 3
            charge = (1+ell/q)*w + (1+ell/r)*q + r
            assert charge <= 12*(w+ell**(2/3)*w**(1/3))
            ncases += 1
    print("threshold balances", ncases)


def cycles(graph):
    return [p for p in nx.simple_cycles(graph) if len(p) >= 3]


def rooted_blocks(g, root, sp):
    dist = nx.single_source_shortest_path_length(g, root)
    blocks = []
    for vertices in nx.biconnected_components(g):
        u = min(vertices, key=dist.get)
        assert sum(dist[x] == dist[u] for x in vertices) == 1
        reach = g.copy()
        reach.remove_node(u)
        side = nx.node_connected_component(reach, next(iter(vertices-{u})))
        assert (vertices-{u}) <= side
        marked = sum(sp[x] for x in side)
        blocks.append((u, side, marked))
    for _, side, marked in blocks:
        child = [(x, s, h) for x, s, h in blocks if s < side]
        leaves = [s for _, s, _ in child if not any(t < s for _, t, _ in child)]
        assert sum(sum(sp[x] for x in s) for s in leaves) <= marked
        assert sum(len(s) for s in leaves) == len(set().union(*leaves))
        if marked < 3:
            assert sum(any(sp[x] for x in s) for s in leaves) <= 2
    return len(blocks)

def atlas():
    blocks = open_cuts = waves = 0
    for graph in nx.graph_atlas_g():
        if not 3 <= len(graph) <= 7 or not nx.is_connected(graph):
            continue
        root = min(graph)
        sp = {x: (x + len(graph[x])) % 2 for x in graph}
        blocks += rooted_blocks(graph, root, sp)
        if not nx.is_biconnected(graph):
            continue
        for cyc in nx.cycle_basis(graph):
            rem = graph.subgraph(set(graph)-set(cyc))
            for part in nx.connected_components(rem):
                contacts = {x for x in cyc if part & set(graph[x])}
                assert len(contacts) >= 2
                open_cuts += 1
        target = max(graph)
        p = nx.shortest_path(graph, root, target)
        old = {frozenset(e) for e in zip(p, p[1:])}
        for cyc in nx.cycle_basis(graph):
            new = {frozenset(e) for e in zip(cyc, cyc[1:]+cyc[:1])}
            if not (old & new):
                continue
            hits = [i for i, x in enumerate(cyc) if x in p]
            assert len(hits) >= 2
            chain = cyc + cyc
            for i, j in zip(hits, hits[1:]+[hits[0]+len(cyc)]):
                leg = chain[i:j+1]
                a, b = p.index(leg[0]), p.index(leg[-1])
                if b < a:
                    a, b = b, a
                    leg = leg[::-1]
                alt = p[:a]+leg+p[b+1:]
                assert nx.is_simple_path(graph, alt)
                assert len(alt) <= len(p)+len(cyc)
                waves += 1
    print("rooted sides, two-contact cuts, wave splices", blocks, open_cuts, waves)


if __name__ == "__main__":
    balance()
    atlas()
