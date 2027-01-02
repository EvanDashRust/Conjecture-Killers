"""Exact controls for choosing and closing across distinct systems."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

stats = Counter()
rng = Random(640127)


def placement():
    for s in range(2, 56):
        h = 32*s*s
        H = rng.randint(h+10, 20*h)
        b = rng.randint(1, H-h)
        Q = 1 << (4*(H+h+s)).bit_length()
        t = Q-b-h//2
        assert t-h//8 > 10*s
        for _ in range(120):
            # Integer coordinates can each stand anywhere in their own weight interval.
            offset = rng.randint(-h//8, h//8)
            x, y = rng.randrange(-s, s+1), rng.randrange(-s, s+1)
            a, c = rng.randrange(1, s+1), rng.randrange(1, s+1)
            L = t + offset + y-x
            assert L > 0
            assert b <= Q-L-a-c <= b+h
            stats["exact closing shifts"] += 1
        for i, j in combinations(range(4), 2):
            assert len(set(range(4)) - {i, j}) == 2
            stats["unaffected round pairs"] += 1


def conflict():
    for s in range(2, 21):
        n = 40*s
        # Two private systems with distinct external ends, unequal weights and arbitrary cross hits.
        openlists = []
        for group in range(2):
            items = list(range(n*(s-1)))
            rng.shuffle(items)
            openlists.append([set(items[i*(s-1):(i+1)*(s-1)]) for i in range(n)])
        weights = [rng.randint(1, s) for _ in range(n)]
        for i in range(n):
            bad = [j for j in range(n) if openlists[0][i] & openlists[1][j]]
            assert len(bad) <= s-1
            assert sum(weights[j] for j in bad) <= s*s
            stats["weighted cross-hit budgets"] += 1
        # Construct explicit closures using genuine paths in a two-terminal chain of triangles.
        # Auxiliary labels 0 and 1 are disjoint from the rail sites and from each other.
        for length in range(1, 2*s+1):
            A = [(0, i) for i in range(s+1)]
            B = [(1, i) for i in range(s+1)]
            P = [A[0]] + [(2, i) for i in range(1, length)] + [B[0]]
            for plus in range(s+1):
                arm = [B[-1]]
                for j in range(s):
                    if j < plus:
                        arm.append((3, j))
                    arm.append((4, j) if j != s-1 else A[-1])
                C = A[::-1] + P[1:-1] + B + arm[1:-1]
                assert len(C) == len(set(C)) == 3*s + length + plus
                stats["single physical cycles"] += 1


def starts():
    for _ in range(7000):
        d = rng.randint(4, 220)
        weights = [rng.randint(1, d) for i in range(240)]
        coords = [0]
        for w in weights:
            coords.append(coords[-1]+w)
        if coords[-1] < 100*d:
            continue
        a = next(i for i, c in enumerate(coords) if c >= 30*d)
        b = next(i for i, c in enumerate(coords) if c >= coords[a]+2*d)
        route = [a] + [rng.randrange(len(coords)) for _ in range(3)] + [b]
        prices = [1, 1, 1, d-3]
        j = next(j for j in range(len(prices))
                 if abs(coords[route[j]]-coords[route[j+1]]) > prices[j])
        assert 29*d <= coords[route[j]] <= 32*d
        stats["first shorter portions"] += 1


def centroid():
    for G in nx.graph_atlas_g():
        if len(G) < 2 or not nx.is_connected(G):
            continue
        T = nx.dfs_tree(G, 0)
        lengths = nx.single_source_shortest_path_length(T, 0)
        height = max(lengths.values()) + 1
        tree = nx.Graph(T)
        for v in tree:
            U = tree.copy()
            U.remove_node(v)
            if max(map(len, nx.connected_components(U))) <= len(G)//2:
                break
        W = nx.shortest_path(T, 0, v)
        H = G.copy()
        H.remove_nodes_from(W)
        parts = list(nx.connected_components(H))
        assert all(len(C) <= len(G)//2 for C in parts)
        if 4*len(W) < len(G):
            A = set()
            for C in sorted(parts, key=len, reverse=True):
                A.update(C)
                if 4*len(A) >= len(G):
                    break
            assert 4*len(A) >= len(G) and 2*len(A) <= len(G)
            assert set(nx.node_boundary(G, A)) <= set(W)
        else:
            assert (len(G)-len(G)//2)*len(G) <= 8*height*(len(G)//2)
        stats["atlas centroid tests"] += 1


if __name__ == "__main__":
    placement()
    conflict()
    starts()
    centroid()
    for key, count in sorted(stats.items()):
        print(key, count)
