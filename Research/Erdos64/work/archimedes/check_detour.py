"""Finite audits of route decompositions, release and conditional donor arithmetic."""
from itertools import combinations
from random import Random

import networkx as nx


def containments(g):
    """All two-approach and off-union comparisons at actual terminal gaps."""
    gaps = pairs = components = edges = 0
    for s, t in combinations(g, 2):
        paths = sorted(nx.all_simple_paths(g, s, t), key=len)
        assert paths
        prices = sorted({len(p)-1 for p in paths})
        for a, b in zip(prices, prices[1:]):
            low = [q for q in paths if len(q) <= a+1]
            sites = set().union(*map(set, low))
            g0 = nx.Graph()
            for p in low:
                nx.add_path(g0, p)
            gaps += 1
            for x, y in combinations(sites, 2):
                valid = False
                for v, w in [(x, y), (y, x)]:
                    left = [[s]] if v == s else nx.all_simple_paths(g0, s, v)
                    for p in left:
                        if w in p or t in p:
                            continue
                        right = [[t]] if w == t else nx.all_simple_paths(
                            g0.subgraph(sites-set(p)), t, w)
                        if any(len(p)+len(q) <= a+2 for q in right):
                            valid = True
                            break
                    if valid:
                        break
                assert valid
                pairs += 1
                if g.has_edge(x, y) and b-a > 1:
                    assert g0.has_edge(x, y)
                    edges += 1
            for c in nx.connected_components(g.subgraph(set(g)-sites)):
                labels = set(nx.node_boundary(g, c))
                if len(labels) < 2:
                    continue
                components += 1
                for x, y in combinations(labels, 2):
                    vals = [len(p)-1 for p in nx.all_simple_paths(
                        g.subgraph(c | {x, y}), x, y) if len(p) >= 3]
                    assert min(vals) >= b-a
                    assert max(vals)-min(vals) <= prices[-1]-b
    return gaps, pairs, components, edges


def trees(g, x, y):
    # Return the ancestor order at the two named terminals as a dictionary.
    if len(g) == 2:
        return {x: None, y: x}
    h = g.subgraph(set(g)-{x})
    blocks = list(nx.biconnected_components(h))
    aux = nx.Graph()
    for i, b in enumerate(blocks):
        for v in b:
            aux.add_edge(v, -1-i)
    assert nx.is_tree(aux)
    below = nx.bfs_tree(aux, y)
    parent = {x: None, y: x}
    for i, b in enumerate(blocks):
        v = next(below.predecessors(-1-i))
        exits = [q for q in b-{v}
                 if (nx.descendants(below, q) | {q}) & set(g[x])]
        assert exits
        z = min(exits, key=lambda q: max(map(len, nx.all_simple_paths(
            h.subgraph(b), v, q))))
        extra = trees(h.subgraph(b), v, z)
        del extra[v]
        assert not (set(parent) & set(extra))
        parent.update(extra)
    return parent


def forest_check(g, x, y):
    p = max(map(len, nx.all_simple_paths(g, x, y)))-1
    forest = trees(g, x, y)
    assert forest[x] is None and forest[y] == x
    def ancestors(v):
        result = set()
        while v is not None:
            assert v not in result
            result.add(v)
            v = forest[v]
        return result
    a = {v: ancestors(v) for v in g}
    assert max(map(len, a.values())) <= p+1
    assert all(u in a[v] or v in a[u] for u, v in g.edges)


def donor():
    tests = 0
    for v in range(4, 44):
        for d in range(1, 90):
            for r in [0, 1, v-1, v, 2*v-1, 3*v, 12345]:
                p = 16*v*(d+1) + r
                k = p//(2*v)
                assert 2 <= k and k*v <= p//2
                assert (2*k-1-d)*4*v >= p
                assert (p-(k*v-1))*4*v >= p
                tests += 1
    sums = 0
    rng = Random(640105)
    for B in range(2, 24):
        for _ in range(32):
            menus = []
            for i in range(2*B+5):
                u = rng.randint(1, B-1)
                a = {u, u+1} | {j for j in range(1, B+1)
                                if rng.randrange(4) == 0}
                menus.append((a, u))
            support = {0}
            lo = hi = 0
            for i, (menu, u) in enumerate(menus):
                active = {u, u+1} if i < B else menu
                support = {x+y for x in support for y in active}
                lo += min(menu)
                hi += max(menu)
                if i >= B-1:
                    assert len(support) == max(support)-min(support)+1
                    assert min(support)-lo <= B**2
                    assert hi-max(support) <= B**2
                    sums += 1
    print("Donor price and order tests", tests, "seed/extension tests", sums)


def contacts():
    # Test the last/following end split after deleting one component.
    rng = Random(10664)
    checked = 0
    for L in range(24, 100):
        for _ in range(40):
            # Integers 1..L-1 are inner Q sites, 0 and L are exterior labels.
            # Use only gaps that avoid at least one outer fourth.
            i = rng.randint(1, L-1)
            j = rng.randint(i, min(L-1, (3*L-1)//4 if i <= L//4 else L-1))
            retained = [True]*(L+1)
            for p in range(i, j+1):
                if p in (i, j) or rng.randrange(2):
                    retained[p] = False
            colors = [0]
            for p in range(1, L+1):
                if not retained[p]:
                    colors.append(-1)
                elif colors[-1] >= 0:
                    colors.append(colors[-1])
                else:
                    colors.append(1 if p > j else rng.randrange(4))
            assert colors[-1] == 1
            v = colors.index(1)
            u = max(p for p in range(v) if colors[p] == 0)
            assert 4*(v-u) <= 3*L+8
            assert all(colors[p] not in (0, 1) for p in range(u+1, v))
            checked += 1
    print("Single missing component end splits", checked)


if __name__ == "__main__":
    donor()
    contacts()
    sums = [0, 0, 0, 0]
    forests = 0
    for g in nx.graph_atlas_g():
        if not 2 <= len(g) <= 6 or not nx.is_connected(g):
            continue
        sums = [a+b for a, b in zip(sums, containments(g))]
        if nx.is_biconnected(g):
            for x, y in combinations(g, 2):
                forest_check(g, x, y)
                forests += 1
    print("All terminal gaps, approaches, off-union components, edges", *sums)
    print("Rooted price-height forests", forests)
