"""Small weighted markers and contact groups. These are not physical minima."""
from collections import Counter
from itertools import combinations, chain
from random import Random
import networkx as nx

rng = Random(529481)
stats = Counter()


def links(path):
    return set(frozenset(x) for x in zip(path, path[1:]))


def internal_tests(G, P, marked, d):
    edges = links(P)
    h, j = [i for i in range(len(P)-1)
            if frozenset(P[i:i+2]) in marked]
    assert len(P)-3 <= d
    classes = {x: (i > h)+(i > j) for i, x in enumerate(P)}
    rest = set(G) - set(P)
    for U in nx.connected_components(G.subgraph(rest)):
        internal = {e for e in marked if e <= U}
        if not internal:
            continue
        K = nx.Graph(G.subgraph(U))
        labels = {x: set(G[x]) & U for x in nx.node_boundary(G, U)}
        mid = set().union(*(labels[x] for x in labels if classes[x] == 1))
        end = set().union(*(labels[x] for x in labels if classes[x] != 1))
        reached = set()
        for x, y in combinations(labels, 2):
            for path in nx.all_simple_paths(G.subgraph(U | {x, y}), x, y):
                if len(path) == 2:
                    continue
                selected = links(path) & marked
                if selected:
                    assert classes[x] != classes[y]
                    if 1 in (classes[x], classes[y]):
                        assert len(selected) == 1 and len(path)-1 <= d+1
                        reached.update(selected)
                        stats["priced middle crossings"] += 1
        if not mid:
            assert len(internal) == 1
            edge = next(iter(internal))
            K.remove_edge(*edge)
            sides = list(nx.connected_components(K))
            assert len(sides) == 2
            types = [{classes[x] for x in labels if labels[x] & B} for B in sides]
            assert {0} in types and {2} in types
            stats["sole extreme bridges"] += 1
            continue
        assert end and internal <= reached
        residual = set(internal)
        # Any separated gate carrying a mark pays all root-to-gate prices.
        for side, opposite in [(mid, end), (end, mid)]:
            root = min(opposite)
            for w in U:
                for V in nx.connected_components(K.subgraph(U - {w})):
                    if V & opposite or not V & side:
                        continue
                    N = K.subgraph(V | {w})
                    used = set()
                    for z in side & V:
                        for arm in nx.all_simple_paths(N, w, z):
                            used.update(internal & links(arm))
                    if not used:
                        continue
                    assert not opposite & V
                    residual.difference_update(used)
                    if root != w:
                        for access in nx.all_simple_paths(K, root, w):
                            assert not V.intersection(access)
                            assert len(access)-1 <= d+1
                            stats["gate approaches"] += 1
                    stats["nonroot gates"] += 1
        # At most two marks at the root of the reduced tree.
        assert len(residual) <= 2
        stats["components with middle exits"] += 1


def weighted(G, a, b):
    H = nx.Graph(G)
    H.remove_edge(a, b)
    paths = [(P, links(P)) for P in nx.all_simple_paths(H, a, b)]
    used = list(map(frozenset, H.edges))
    index = {x: i for i, x in enumerate(used)}
    route_masks = [sum(1 << index[e] for e in E) for _, E in paths]
    triples = list(combinations(range(len(used)), 3))
    if len(triples) > 550:
        triples = rng.sample(triples, 550)
    t = len(G)+3
    eligible = []
    for T in triples:
        mask = sum(1 << i for i in T)
        if any(x & mask == mask for x in route_masks):
            continue
        picks = [j for j, x in enumerate(route_masks) if (x & mask).bit_count() == 2]
        assert picks
        eligible.append((picks, T))
    stats["compatible two-only triples"] += len(eligible)
    for picks, T in rng.sample(eligible, min(len(eligible), 25)):
        F = {used[i] for i in T}
        p = max(len(edges)+(t-1)*len(F & edges) for _, edges in paths)
        assert 2*t <= p < 3*t
        d = p-2*t
        for i in rng.sample(picks, min(8, len(picks))):
            P, edges = paths[i]
            assert len(edges)-2 <= d
            stats["three-portion systems"] += 1
            if not all(set(P) & f for f in F):
                internal_tests(G, P, F, d)
        for v in G:
            arms = {next(iter(e-{v})) for e in F if v in e}
            for x, y in combinations(arms, 2):
                if v in (a, b):
                    continue
                js = [j for j in picks if all(frozenset([v, i]) in paths[j][1]
                                               for i in [x, y])]
                assert js
                P = paths[js[0]][0]
                blocked = set(P)
                assert len(blocked) <= d+3
                for U in nx.connected_components(H.subgraph(set(H)-blocked)):
                    targets = U & arms
                    if not targets:
                        continue
                    entry = next(i for i in U if set(H[i]) & (blocked-{v}))
                    for z in targets - {entry}:
                        assert all(len(Q)-1 <= d for Q in
                                   nx.all_simple_paths(H.subgraph(U), entry, z))
                    stats["star tests"] += 1


def main():
    graphs = [G for G in nx.graph_atlas_g()
              if len(G) >= 4 and min(dict(G.degree()).values()) >= 3]
    graphs += [nx.circular_ladder_graph(k) for k in [4, 5, 6]]
    graphs += [nx.random_regular_graph(3, 10, seed=i) for i in range(50)]
    for G in graphs:
        if nx.node_connectivity(G) < 3:
            continue
        pairs = [(a, b) for a, b in G.edges if G.degree(a) == G.degree(b) == 3]
        if len(G) > 7:
            pairs = rng.sample(pairs, min(3, len(pairs)))
        for a, b in pairs:
            weighted(G, a, b)
            stats["marker assignments"] += 1
    for k, value in sorted(stats.items()):
        print(k, value)
    print("OK")


if __name__ == "__main__":
    main()
