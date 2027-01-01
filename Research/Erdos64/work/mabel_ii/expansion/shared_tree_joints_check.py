"""Check the joint split, private site visibility and geodesic charging."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random
import networkx as nx


rng = Random(2017064)
count = Counter()


def articulation_check(G):
    # Verify every block and a sample of arbitrary label and cut choices.
    for K0 in nx.biconnected_components(G):
        if len(K0) < 3:
            continue
        K = set(K0)
        off = set(G) - K
        sockets = {}
        for R in nx.connected_components(G.subgraph(off)):
            N = set(nx.node_boundary(G, R))
            assert len(N) == 1
            for x in R:
                sockets[x] = next(iter(N))
        for _ in range(6):
            Y = {x for x in G if rng.random() < 0.3}
            Q = {x for x in K if rng.random() < 0.2}
            D = Y | Q
            G0 = G.subgraph(set(G)-D)
            company = {v: j for j, C in enumerate(nx.connected_components(G0))
                       for v in C}
            for P in nx.connected_components(G.subgraph(K-Q)):
                pieces = list(nx.connected_components(G.subgraph(P-Y)))
                assert len({company[next(iter(W))] for W in pieces}) == len(pieces)
                used = set()
                for x in P-Y:
                    for y in set(G[x]).intersection(Y-K):
                        assert sockets[y] == x
                    for C in nx.connected_components(G.subgraph(off-Y)):
                        if set(C).isdisjoint(G[x]):
                            continue
                        labels = set(nx.node_boundary(G, C)) - {x}
                        assert labels <= Y-K
                        assert all(sockets[y] == x for y in labels)
                        assert used.isdisjoint(C)
                        used.update(C)
                        count["arms"] += 1
                count["private_components"] += len(pieces)
        count["blocks"] += 1


def net_check(G):
    for r in (1, 2, 3, 4):
        order = list(G)
        rng.shuffle(order)
        chosen = []
        absorbed = set()
        for x in order:
            if x in absorbed:
                continue
            chosen.append(x)
            absorbed.update(nx.single_source_shortest_path_length(G, x, r))
        distances, paths = nx.multi_source_dijkstra(G, chosen)
        cells = defaultdict(set)
        for x, route in paths.items():
            cells[route[0]].add(x)
        assert max(distances.values()) <= r
        assert len(chosen) <= len(G)/(1 + r//2) + nx.number_connected_components(G)
        for x, W in cells.items():
            assert nx.is_connected(G.subgraph(W))
            assert set(nx.single_source_shortest_path_length(G, x, r//2)) <= W
            assert nx.diameter(G.subgraph(W)) <= 2*r
            count["cells"] += 1


def geodesic_check(G):
    S = {x for x in G if rng.randrange(3)}
    if not S:
        return
    distances = dict(nx.all_pairs_shortest_path_length(G))
    for r in range(1, min(7, nx.diameter(G)//2 + 1)):
        paths = []
        for x in S:
            for y, val in distances[x].items():
                if val == r:
                    paths.append(nx.shortest_path(G, x, y))
        rng.shuffle(paths)
        used, selected = set(), []
        for path in paths:
            if used.isdisjoint(path):
                selected.append(path)
                used.update(path)
        assert len(used) == len(selected)*(r+1)
        paid = defaultdict(int)
        cap = max(sum(distances[x][v] <= 2*r for v in S) for x in G)
        for v in S:
            target = min(selected, key=lambda path: min(distances[v][w] for w in path))
            assert min(distances[v][w] for w in target) <= r
            assert distances[v][target[0]] <= 2*r
            paid[target[0]] += 1
        assert max(paid.values()) <= cap
        assert len(selected)*cap >= len(S)
        count["geodesic_segments"] += len(selected)
        count["covered_marks"] += len(S)


for G in nx.graph_atlas_g():
    if len(G) > 2 and nx.is_connected(G):
        articulation_check(G)
        geodesic_check(G)
for i in range(80):
    H = nx.random_labeled_tree(rng.randint(20, 100), seed=i)
    net_check(H)
    geodesic_check(H)
    H.add_edges_from(rng.sample(list(nx.non_edges(H)), 7))
    net_check(H)
    geodesic_check(H)
for key in sorted(count):
    print(key, count[key])
