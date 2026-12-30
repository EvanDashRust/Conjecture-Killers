"""Check local separating sets, prunings and short disjoint access. NetworkX 3.x."""
from fractions import Fraction
from itertools import combinations
from random import Random

import networkx as nx

rng = Random(64811)


def test_regions():
    cases = nested = 0
    for g in nx.graph_atlas_g():
        if len(g) < 5 or not nx.is_connected(g):
            continue
        zones = {}
        for v in g:
            h = g.copy()
            h.remove_node(v)
            comp = max(nx.connected_components(h), key=len)
            if len(comp)*2 <= len(g):
                continue
            small = set(g)-comp
            assert nx.is_connected(g.subgraph(small))
            zones[v] = small
        for a, b in combinations(zones.values(), 2):
            assert not a & b or a <= b or b <= a
            nested += bool(a & b)
            cases += 1
    print("zone pairs", cases, "nested", nested)


def test_arcs():
    clean = blocked = 0
    for s in range(3, 47):
        step = (s-1)//2
        for trial in range(80):
            labels = [set(rng.sample(range(1+trial % 6),
                        1 if trial % 6 == 0 or trial % 4 else 2)) for _ in range(s)]
            keep = False
            for i in range(s):
                j = (i+step) % s
                if len(labels[i] | labels[j]) > 1:
                    keep = True
                    assert s-2*step in [1, 2]
            if keep:
                clean += 1
            else:
                assert len(set.union(*labels)) <= 2
                blocked += 1
    print("unblocked arcs", clean, "two-zone fallback", blocked)


def test_menger():
    successes = 0
    for _ in range(800):
        n = rng.randint(6, 17)
        g = nx.gnp_random_graph(n, rng.uniform(0.12, 0.55), seed=rng, directed=True)
        g.remove_edges_from([(u, v) for u, v in g.edges if v < 2 or u >= n-2])
        start = {-1}
        target = {-2}
        g.add_edges_from([(-1, 0), (-1, 1), (n-2, -2), (n-1, -2)])
        if not nx.has_path(g, -1, -2):
            continue
        p = nx.shortest_path(g, -1, -2)
        h = nx.DiGraph()
        nx.add_path(h, p)
        longest = len(p)-2
        for v in p[1:-1]:
            f = g.subgraph(set(g)-{v})
            if not nx.has_path(f, -1, -2):
                break
            path = nx.shortest_path(f, -1, -2)
            nx.add_path(h, path)
            longest = max(longest, len(path)-2)
        else:
            paths = list(nx.node_disjoint_paths(h, -1, -2))
            assert len(paths) == 2
            assert set.intersection(*map(set, paths)) == start | target
            assert len(h)-2 <= longest*(longest+1)
            successes += 1
    print("two routed paths in short union", successes)

def ratio(g, vertices):
    best = Fraction(1)
    choice = set()
    for k in range(1, len(vertices)//2+1):
        for parts in combinations(sorted(vertices), k):
            other = set().union(*(g[v] for v in parts)) & vertices - set(parts)
            r = Fraction(len(other), k)
            if r < best:
                best, choice = r, set(parts)
    return best, choice


def test_pruning():
    cases = losses = 0
    for _ in range(160):
        g = nx.gnp_random_graph(10, rng.uniform(0.3, 0.9), seed=rng)
        alpha, _ = ratio(g, set(g))
        if not alpha:
            continue
        removed = set(rng.sample(list(g), 1))
        rest = set(g)-removed
        while True:
            r, choice = ratio(g, rest)
            if r >= alpha/2:
                break
            rest -= choice
        if len(rest) >= len(g)/2:
            assert len(g)-len(rest)-len(removed) <= 2*len(removed)/alpha
            cases += 1
            losses += len(g)-len(rest)-len(removed)
    print("prunings within half budget", cases, "additional sites", losses)


if __name__ == "__main__":
    test_regions()
    test_arcs()
    test_menger()
    test_pruning()
