"""Checks local class splitting and low-congestion tours.

The comparison-order input to the six-times-rank conclusion is conditional.
For general finite examples we leave the exceptional degree-two centers paid.
"""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx

COUNT = Counter()
RNG = Random(515553)


def edge(x, y):
    return tuple(sorted((x, y)))


def dyadic_free(g):
    return not any(len(c) & (len(c)-1) == 0 for c in nx.simple_cycles(g))


def bits_rank(rows):
    piv = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in piv:
                piv[i] = x
                break
            x ^= piv[i]
    return len(piv)


def metric_tour(g, v):
    # The complete distance graph and the Voronoi tree are constructed
    # separately, so equality of the two cost multisets is tested.
    f = g.copy()
    f.remove_node(v)
    roots = sorted(g[v])
    d = {x:nx.single_source_shortest_path_length(f, x) for x in roots}
    metric = nx.Graph()
    for x, y in combinations(roots, 2):
        metric.add_edge(x, y, weight=d[x][y]+2)
    tree = nx.minimum_spanning_tree(metric)
    expected = sorted(z["weight"] for u, w, z in tree.edges(data=True))
    for u, w in tree.edges:
        assert not (set(nx.shortest_path(f, u, w)[1:-1]) & set(roots))

    owner = {i:min(roots, key=lambda r:(d[r][i], r)) for i in f}
    cell = nx.Graph()
    physical = nx.Graph()
    physical.add_nodes_from(f)
    for i in f:
        r = owner[i]
        if r != i:
            pred = min(j for j in f[i] if d[r][j]+1 == d[r][i])
            assert owner[pred] == r
            physical.add_edge(pred, i)
    for i, j in f.edges:
        x, y = owner[i], owner[j]
        if x == y:
            continue
        c = d[x][i]+d[y][j]+3
        if not cell.has_edge(x, y) or cell[x][y]["weight"] > c:
            cell.add_edge(x, y, weight=c, actual=(i, j))
    ct = nx.minimum_spanning_tree(cell)
    assert sorted(z["weight"] for x,y,z in ct.edges(data=True)) == expected
    for x, y, z in ct.edges(data=True):
        physical.add_edge(*z["actual"])
    assert nx.is_tree(physical)
    root = RNG.choice(roots)
    depth = nx.single_source_shortest_path_length(ct, root)
    contour = []
    def visit(i, p=None):
        contour.append(i)
        nb = list(set(physical[i]) - {p})
        RNG.shuffle(nb)
        r = owner[i]
        # A neighbor closer to r, if any, starts the remaining route
        # to this cell's own root. It must be prioritized first or last.
        def closer(j):
            return owner[j] == r and d[r][j] < d[r][i]
        nb.sort(key=closer, reverse=(depth[r] % 2 == 0))
        for j in nb:
            visit(j, i)
            contour.append(i)
    visit(root)
    selection = {}
    for i, x in enumerate(contour[:-1]):
        if x in depth and (x not in selection or depth[x] % 2):
            selection[x] = i
    assert len(selection) == len(roots)
    ordered = sorted(roots, key=selection.get)
    assert ordered[0] == root
    use = Counter()
    actual_lengths = []
    for x, y in zip(ordered, ordered[1:] + ordered[:1]):
        i, j = selection[x], selection[y] or len(contour)-1
        assert j > i
        arcs = [(owner[a], owner[b]) for a,b in zip(contour[i:j], contour[i+1:j+1])
                if owner[a] != owner[b]]
        assert 1 <= len(arcs) <= 3
        COUNT["hops " + str(len(arcs))] += 1
        p = [v] + nx.shortest_path(physical, x, y)
        assert len(p) == len(set(p))
        assert len(p) <= sum(ct[a][b]["weight"] for a,b in arcs)
        assert all(g.has_edge(a,b) for a,b in zip(p, p[1:]+p[:1]))
        use.update(edge(a,b) for a,b in zip(p, p[1:]+p[:1]))
        actual_lengths.append(len(p))
    assert max(use.values()) <= 2
    for s in (1, 2, 3):
        assert sum(x**s for x in actual_lengths) <= 2 * 3**(s-1) * sum(x**s for x in expected)
    COUNT["center orders"] += 1
    return tree


def split(g, L, trees, short=None):
    c = {}
    arcs = {}
    for v, t in trees.items():
        r = nx.Graph()
        r.add_nodes_from(g[v])
        r.add_edges_from((x,y) for x,y,z in t.edges(data=True) if z["weight"] <= L)
        c[v] = nx.number_connected_components(r)
        for comp in nx.connected_components(r):
            for x in comp:
                arcs[v,x] = (v, min(comp))
    j = nx.Graph()
    for x,y in g.edges:
        j.add_edge(arcs[x,y], arcs[y,x])
    assert len(j.edges) == len(g.edges)
    components = list(nx.connected_components(j))
    h = 1-len(components)+sum(x-1 for x in c.values())
    assert h >= 0
    if short is not None:
        e = {edge(x,y):k for k,(x,y) in enumerate(g.edges)}
        chain = nx.Graph()
        chain.add_nodes_from(range(len(e)))
        rows = []
        for seq in short:
            if len(seq) > L:
                continue
            names = [e[edge(x,y)] for x,y in zip(seq, seq[1:]+seq[:1])]
            nx.add_cycle(chain, names)
            rows.append(sum(1 << i for i in names))
            assert all(arcs[x,seq[i-1]] == arcs[x,seq[(i+1)%len(seq)]]
                       for i,x in enumerate(seq))
        tau = len(g.edges)-len(g)+1-bits_rank(rows)
        assert 0 <= h <= tau
        assert nx.number_connected_components(chain) == len(components)
    if max(c.values()) == 1:
        assert len(components) == 1
        return c, h
    bad = 0
    special = 0
    for comp in components:
        jj = j.subgraph(comp)
        assert len(comp) == 2 or nx.is_biconnected(jj)
        ports = [x for x in comp if c[x[0]] >= 2]
        assert len(ports) >= 2
        if len(ports) == 2:
            if ports[0][0] == ports[1][0]:
                assert h == 1 and len(components) == 1
                special += 1
            elif any(jj.degree(x) > 2 for x in ports):
                bad += 1
    hi = sum(c[v]-1 for v in g if g.degree(v) >= 5)
    assert hi <= 6*h if special else hi <= 6*(h-1) + 2*bad
    if bad <= 3:
        assert hi <= 6*h
        COUNT["at most three exceptional centers"] += 1
    COUNT["splits with a local separation"] += 1
    COUNT["paid centers"] += bad
    return c, h


def tests(g, exhaustive):
    trees = {v:metric_tour(g, v) for v in g}
    cuts = {2} | {z["weight"] for t in trees.values() for x,y,z in t.edges(data=True)}
    short = list(nx.simple_cycles(g)) if exhaustive else None
    for L in sorted(cuts):
        split(g, L, trees, short)
        COUNT["thresholds"] += 1


def negative_controls():
    # All squares of a ladder become twelve-cycles. They form a single
    # global class. At the identified site the two local classes differ.
    g = nx.Graph()
    n = 7
    ladder = nx.ladder_graph(n)
    a = 2*n
    for x,y in ladder.edges:
        nx.add_path(g, [x % (n-1) if x < n else x, a, a+1,
                        y % (n-1) if y < n else y])
        a += 2
    assert dyadic_free(g)
    t = {v:metric_tour(g,v) for v in g}
    c,h = split(g, 12, t, list(nx.simple_cycles(g)))
    assert c[0] == 2 and h == 1 and sum(j-1 for j in c.values()) == 1
    print("Folded ladder, global classes 1, local classes at the seam 2, rank", h)

    # An MST in the pair metric requires all these entries to use the
    # same edge. A tree contour instead gives edge congestion two.
    v, mid, near = 0, 1, 2
    g = nx.Graph()
    nx.add_path(g, [v, near, mid])
    for k in range(12):
        t = 3+4*k
        nx.add_path(g, [v,t,t+1,t+2,t+3,mid])
    assert dyadic_free(g)
    mst = metric_tour(g, v)
    assert mst.degree(near) == 12
    assert all(mid in nx.shortest_path(g.subgraph(set(g)-{v}), x,y) for x,y in mst.edges)
    print("High-hub fixture, compulsory MST edge load 12, tour edge load at most 2")


def run():
    negative_controls()
    for g in nx.graph_atlas_g():
        if len(g) >= 3 and nx.is_biconnected(g):
            tests(g, True)
            COUNT["atlas"] += 1
    for _ in range(48):
        n = RNG.randrange(8, 27)
        g = nx.cycle_graph(n)
        g.add_edges_from((x,y) for x,y in combinations(range(n),2) if RNG.random() < .14)
        tests(g, False)
        COUNT["random"] += 1
    for k,v in sorted(COUNT.items()):
        print(k, v)
    print("Local ranks, return prices, cyclic tours and edge use passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
