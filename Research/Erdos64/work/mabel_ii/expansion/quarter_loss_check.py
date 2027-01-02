"""Controls on one genuine physical system of four lifted turns at a time."""
from collections import Counter
from itertools import permutations, product
from random import Random

import networkx as nx

stats = Counter()
rng = Random(941622)


def systems():
    # The gate edges have short and long true passages with private interiors.
    # The graph models the routing, not dyadic avoidance.
    for trial in range(110):
        J = nx.path_graph(10)
        for i in range(3):
            a, b = rng.sample(range(10), 2)
            J.add_edge(a, b)
        Y = set(range(1, 9))
        x, y = -1, -2
        T = J.copy()
        for i in Y:
            T.add_edges_from([(i, 10+i), (10+i, x), (10+i, y)])
            T.add_edges_from([(i, 20+i), (20+i, 30+i), (30+i, 10+i)])
        main = ([0, 1], [9, 8], [3, 4])
        Z = {x, y} | set().union(*map(set, main))

        def test(paths):
            P, Q, R = paths
            assert len(set().union(*map(set, paths))) == sum(map(len, paths))
            i, j, k, l = P[-1], R[0], R[-1], Q[-1]
            assert {i, j, k, l} <= Y and len({i, j, k, l}) == 4
            # At each gate both choices differ by 2. Test all combinations
            # on one of the two orientations, alternating across the tests.
            a, b = (x, y) if rng.randrange(2) else (y, x)
            for widths in product((0, 2), repeat=4):
                def turn(i, width):
                    return [i]+([20+i, 30+i] if width else [])+[10+i]
                L = P[:-1]+turn(i, widths[0])+[a]+turn(j, widths[1])[::-1]
                L += R[1:-1]+turn(k, widths[2])+[b]+turn(l, widths[3])[::-1]
                L += Q[-2::-1]
                assert nx.is_simple_path(T, L)
                assert len(L)-1 == sum(len(p)-1 for p in paths)+8+sum(widths)
                stats["simple turn systems"] += 1

        H = J.subgraph(set(J)-Z)
        for U in nx.connected_components(H):
            if len(U & Y) > 1:
                for j, k in permutations(sorted(U & Y), 2):
                    for R in nx.all_simple_paths(H.subgraph(U), j, k):
                        test([main[0], main[1], R])
                        stats["spare replacements"] += 1
            for h, path in enumerate(main):
                for i, w in enumerate(path):
                    for v in set(J[w]) & U:
                        for last in U & Y:
                            tails = [[v]] if last == v else nx.all_simple_paths(
                                H.subgraph(U), v, last)
                            for suffix in tails:
                                paths = list(main)
                                paths[h] = path[:i+1]+suffix
                                test(paths)
                                stats["local replacement " + str(h)] += 1


def depth():
    for G in nx.graph_atlas_g():
        if len(G) <= 3 or nx.node_connectivity(G) < 3:
            continue
        Z = set(rng.sample(sorted(G), 3))
        H = G.subgraph(set(G)-Z)
        levels = Counter()
        for U in nx.connected_components(H):
            F = nx.dfs_tree(H, min(U))
            levels.update(nx.single_source_shortest_path_length(F, min(U)).values())
        for d in range(len(G)):
            assert sum(levels[i] for i in range(d+1)) <= len(Z)*5**(d+1)
            stats["depth tests"] += 1


if __name__ == "__main__":
    systems()
    depth()
    for k, value in sorted(stats.items()):
        print(k, value)
    assert len(stats) == 6
    print("OK")
