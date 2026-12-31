"""Synthetic structural tests, using networkx, no minimum or cycle restriction."""
from itertools import combinations
from random import Random
from collections import Counter
import networkx as nx

rng = Random(8534108)
stats = Counter()


def assembly(depth):
    # Parent raw = K4 - terminal edge, with opposite edge expanded.
    gen = iter(range(1000000))
    levels = []

    def build(s, t, d):
        a, b = next(gen), next(gen)
        outer = nx.Graph([(s, a), (s, b), (t, a), (t, b)])
        n = rng.randint(1, 4)
        child = rng.randrange(n)
        u = a
        joints = [a]
        blocks = []
        if rng.randrange(2):
            u = next(gen)
            joints.append(u)
            blocks.append(nx.Graph([(a, u)]))
        for i in range(n):
            if i and rng.randrange(2):
                z = next(gen)
                blocks.append(nx.Graph([(u, z)]))
                u = z
                joints.append(u)
            elif i:
                stats['identifications'] += 1
            v = b if i+1 == n and rng.randrange(2) else next(gen)
            if i == child and d:
                F = build(u, v, d-1)
            else:
                f, g = next(gen), next(gen)
                F = nx.Graph([(u, f), (u, g), (v, f), (v, g), (f, g)])
            blocks.append(F)
            joints.append(v)
            u = v
        if u != b:
            joints.append(b)
            blocks.append(nx.Graph([(u, b)]))
        X = nx.compose_all(blocks)
        Y = nx.compose(outer, X)
        assert nx.is_biconnected(Y)
        levels.append((Y, X, outer, joints, blocks))
        return Y

    H = build(next(gen), next(gen), depth)
    return H, levels[::-1]
def series(X, joints, blocks):
    s, t = joints[0], joints[-1]
    ranges = set()
    for a, b in combinations(range(len(joints)), 2):
        W = frozenset().union(*(B.nodes() for B in blocks[a:b]))
        ranges.add(W - {joints[a], joints[b]})
    block_sets = [set(B)-set(joints) for B in blocks]
    for u, v in combinations(X, 2):
        for W in nx.connected_components(X.subgraph(set(X)-{u, v})):
            if s in W or t in W:
                continue
            if {x for w in W for x in X[w] if x not in W} != {u, v}:
                continue
            if W.intersection(joints):
                assert frozenset(W) in ranges
                stats['spanning'] += 1
            else:
                assert any(W <= B for B in block_sets)
                stats['internal'] += 1


for j in range(72):
    H, levels = assembly(rng.randrange(1, 10))
    n = len(H)
    cost = 0
    for i, (Y, X, A, joints, blocks) in enumerate(levels):
        a, b = joints[0], joints[-1]
        Z = X.copy()
        if i+1 < len(levels):
            child = levels[i+1][1]
            Z.remove_edges_from(child.edges())
            Z.remove_nodes_from(list(nx.isolates(Z)))
            stats['removed'] += 1
        assert nx.is_connected(Z)
        assert sum(d < 3 for _, d in Z.degree()) <= 4
        assert sum(d < 3 for _, d in A.degree()) <= 4
        assert set(A) & set(Z) == {a, b}
        assert not nx.intersection(A.subgraph([a, b]), Z.subgraph([a, b])).size()
        assert nx.shortest_path_length(Z, a, b) >= len(blocks)
        w = len(Z)+len(A)
        cost += w
        m = len(levels[i+2][0]) if i+2 < len(levels) else 0
        assert w <= len(Y)-m+4
        stats['layers'] += 1
        if len(X) <= 29:
            series(X, joints, blocks)
    assert cost <= 2*n+4*len(levels)
for k in sorted(stats):
    print(k, stats[k])
assert min(stats.values()) > 0
