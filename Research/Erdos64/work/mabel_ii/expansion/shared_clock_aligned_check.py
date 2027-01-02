"""Run python -B shared_clock_aligned_check.py with NetworkX."""

from itertools import combinations, permutations
from random import Random

import networkx as nx

rng = Random(6173443)


def fan_pairs(g, s):
    # A trivial initial arm can continue by a leaf edge at s.
    pairs = {(s, s)}
    for u in g:
        paths = [[s]] if s == u else nx.all_simple_paths(g, s, u)
        for path in paths:
            h = g.subgraph(set(g) - set(path[1:]))
            pairs.update((u, v) for v in nx.node_connected_component(h, s))
            if all((u, v) in pairs for v in g if v != u):
                break
    return pairs


def middle():
    graphs = tests = bypass = 0
    for g in nx.graph_atlas_g():
        if not 4 <= len(g) <= 6 or not nx.is_connected(g):
            continue
        graphs += 1
        f = {s: fan_pairs(g, s) for s in g}
        for a, b, c, y in permutations(g, 4):
            tests += 1
            if (a, c) in f[b]:
                continue
            # Site b would also work with one arm to a and one to p_b.
            for t in g:
                if (t, y) not in f[b] or (t, a) in f[b]:
                    continue
                bypass += 1
                # If b failed, the last center c always works.
                for z in g:
                    if (z, y) in f[c]:
                        assert (z, a) in f[c] or (z, b) in f[c]
    return graphs, tests, bypass


def core(g, T):
    h = g.copy()
    h.add_node(-1)
    h.add_edges_from((-1, t) for t in T)
    answer = set(T)
    for component in nx.biconnected_components(h):
        if -1 in component:
            answer.update(component - {-1})
    return answer


def joint_tests():
    tagged = compared = rank = 0
    for case in range(200):
        red = {0, 1, 2, 3}
        blue = {4, 5}
        terminals = red | blue
        g = nx.gnp_random_graph(13, rng.uniform(.04, .20), seed=rng)
        for a in red:
            # Some ordinary twigs and some genuine two-exit regions.
            v = len(g)
            y = rng.choice([4, 5, 6, 7])
            nx.add_path(g, [a, v, v + 1, y])
            if rng.random() < 0.15:
                g.add_edge(v, 9)
        blue_reach = set().union(*(nx.node_connected_component(
            g.subgraph(set(g) - red), t) for t in blue))
        regions = []
        for a in red:
            h = g.subgraph(set(g) - {a})
            K = core(h, terminals - {a})
            for v in set(g[a]) - terminals:
                if case < 30:
                    test = h.copy()
                    test.add_edges_from((-1, t) for t in terminals - {a})
                    assert (v in K) == (nx.node_connectivity(test, v, -1) >= 2)
                    rank += 1
            for U in nx.connected_components(h.subgraph(set(h) - K)):
                if not U & set(g[a]) & blue_reach:
                    continue
                neighbors = set(nx.node_boundary(g, U))
                assert a in neighbors and len(neighbors) == 2
                y, = neighbors - {a}
                assert y not in red
                for W, z in regions:
                    assert not U & W and y not in W and z not in U
                    compared += 1
                regions.append((U, y))
                tagged += 1
        survivors = set(g) - red - set().union(*(U for U, _ in regions))
        for U, y in regions:
            assert nx.node_connected_component(g.subgraph(survivors), y) & blue
    return rank, tagged, compared

def split_trees():
    tested = kept = 0
    for _ in range(25):
        h = nx.Graph()
        donors = []
        for d in range(7):
            tree = nx.random_labeled_tree(9, seed=rng)
            contacts = rng.choices(list(tree), k=5)
            used = {contacts[0]}
            for y in contacts:
                used.update(nx.shortest_path(tree, contacts[0], y))
            h.add_nodes_from(("d", d, w) for w in used)
            h.add_edges_from((("d", d, u), ("d", d, v))
                             for u, v in tree.subgraph(used).edges)
            donors.append(contacts)
        for a in range(5):
            starts = sorted(rng.sample(range(16), 7))
            ends = [rng.randrange(x + 1, 18) for x in starts]
            first = 0
            last = max(range(1, 7), key=lambda t: ends[t])
            used = set()
            for d, (x, p) in enumerate(zip(starts, ends)):
                y = ("d", d, donors[d][a])
                if d in {first, last}:
                    pos = x if d == first else p
                    used.add(pos)
                    h.add_edge(("a", a, pos), y)
                else:
                    b = ("b", a, d)
                    used.update((x, p))
                    h.add_edges_from([(b, ("a", a, x)), (b, ("a", a, p)), (b, y)])
            nx.add_path(h, [("a", a, i) for i in sorted(used)])
        for v in list(h):
            if h.degree(v) == 2:
                x, y = h[v]
                assert not h.has_edge(x, y)
                h.remove_node(v)
                h.add_edge(x, y)
        assert nx.node_connectivity(h) >= 3
        kept += len(h)
        for _ in range(30):
            g = h.copy()
            size = rng.randrange(3)
            g.remove_nodes_from(rng.sample(list(h), size))
            g.remove_edges_from(rng.sample(list(g.edges), 2 - size))
            assert nx.is_connected(g)
            tested += 1
    return kept, tested


if __name__ == "__main__":
    print("Off-rail graphs, ordered triples with joint, last-center tests", middle())
    print("Rank tests, regions, pairs of regions", joint_tests())
    print("Tree split sites, mixed losses", split_trees())
