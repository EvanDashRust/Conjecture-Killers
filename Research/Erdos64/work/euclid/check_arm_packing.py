"""Forest selection in arm quotients, and physical ring and cubic-vertex tests."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(649336)
counts = Counter()


def paths_in_forest(tree, t):
    tree = tree.copy()
    while len(set(tree) & t) >= 2:
        for u in list(tree):
            while u in tree and tree.degree(u) == 1 and u not in t:
                v = next(iter(tree[u]))
                tree.remove_node(u)
                u = v
        paths = []
        for u, v in combinations(sorted(set(tree) & t), 2):
            q = nx.shortest_path(tree, u, v)
            paths.append((sum(tree.degree(w) == 3 for w in q), q))
        n, use = min(paths)
        assert n <= 1
        yield use
        tree.remove_nodes_from(use)


def test_forest(g, t):
    forest = nx.Graph()
    while True:
        h = g.copy()
        h.remove_nodes_from(v for v in forest if forest.degree(v) != 2)
        remaining = sorted(t-set(forest))
        found = None
        for s in remaining:
            targets = t | set(forest)
            for u, v in nx.bfs_edges(h, s):
                if v in targets:
                    found = nx.shortest_path(h, s, v)
                    break
            if found:
                break
        if not found:
            break
        assert set(found[1:-1]).isdisjoint(t | set(forest))
        nx.add_path(forest, found)
    paid = {v for v in forest if forest.degree(v) != 2}
    for cc in nx.connected_components(g.subgraph(set(g)-paid)):
        assert len(set(cc) & t) <= 1
    use = []
    for cc in nx.connected_components(forest):
        assert all((v in t) == (forest.degree(v) == 1) for v in cc)
        assert all(forest.degree(v) <= 3 for v in cc)
        paths = list(paths_in_forest(forest.subgraph(cc), t))
        assert len(paths) == len(set(cc) & t)//2
        use.extend(paths)
        counts['trees'] += 1
    seen = set()
    for p in use:
        assert not (seen & set(p)) and nx.is_simple_path(g, p)
        seen.update(p)
        assert p[0] in t and p[-1] in t and not (t & set(p[1:-1]))
    assert len(paid)+len(paid & t) <= 7*len(use)
    counts['quotients'] += 1
    counts['disjoint_paths'] += len(use)


for n in range(6, 27):
    for _ in range(20):
        g = nx.gnp_random_graph(n, rng.choice([0.1, 0.2, 0.4]), seed=rng)
        test_forest(g, set(rng.sample(range(n), rng.randint(2, n))))

# The graphs below have ordinary losses and need no numerical minimum.
def physical(tips, longer):
    g = nx.Graph()
    for i, tip in enumerate(tips):
        v, b, p, w, c, u = range(6*i, 6*i+6)
        nx.add_cycle(g, [v, p, w, c, b])
        g.add_edges_from([(-1, v), (-2, b)])
        if tip:
            g.add_edges_from([(u, w), (u, p if tip == 1 else c)])
        if longer:
            nx.add_path(g, [p]+list(range(500+7*i, 507+7*i))+[c])
    return g


def short_cycle(g):
    for c in nx.simple_cycles(g, length_bound=8):
        if len(c) in (4, 8):
            return c
    return None


for _ in range(18):
    cells = list(range(15))
    rng.shuffle(cells)
    h = physical([rng.randrange(3) for _ in range(18)], rng.randrange(2))
    assert not short_cycle(h)
    g = h.copy()
    g.remove_nodes_from(x for i in cells for x in (6*i, 6*i+1))
    ports = [rng.sample([6*i+2, 6*i+4], 2) for i in cells]
    for a, b in combinations(ports, 2):
        for u in a:
            for v in b:
                if nx.has_path(g, u, v):
                    assert nx.shortest_path_length(g, u, v) >= 8
    degrees = dict(g.degree())
    for ring_size in (3, 5, 15):
        r = g.copy()
        for j in range(0, 15, ring_size):
            ring = ports[j:j+ring_size]
            for a, b in zip(ring, ring[1:]+ring[:1]):
                r.add_edge(a[1], b[0])
        assert all(r.degree(u) == h.degree(u) for u in r if u >= 0)
        assert not short_cycle(r)
        counts['port_rings'] += 1
    r = g.copy()
    for (x, y), (a, b) in zip(nx.petersen_graph().edges(), ports, strict=True):
        r.add_edges_from([(1000+x, a), (1000+y, b)])
    assert all(r.degree(u) == h.degree(u) for u in g if u >= 0)
    assert all(r.degree(u) == 3 for u in set(r)-set(g))
    assert not short_cycle(r)
    counts['cubic_restorations'] += 1
print(dict(sorted(counts.items())))
