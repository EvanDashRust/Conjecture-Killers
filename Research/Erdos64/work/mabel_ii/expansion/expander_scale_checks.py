"""Check arbitrary-modulus holes, marker classes and chord capacities."""

from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx


def holes():
    stats = Counter()
    for T in (8, 16, 32, 64, 128):
        for g in range(1, 13):
            D = 2*g + 1
            low = {(3*g+j) % g: (j if j else g) for j in range(g)}
            for a in range(1, T+1, g+1):
                b = a + g*((T-a)//g)
                if b-a < D:
                    continue
                p = low[(2*T-a) % g]
                assert 1 <= p <= D
                count = 0
                for j in range(g, 2*T, g):
                    if 2*T-b-1 <= j <= 2*T-a-D:
                        assert a <= 2*T-p-j <= b
                        assert (2*T-p-j-a) % g == 0
                        count += 1
                assert count >= (b-a-D)/g - 1
                stats["progressions"] += 1
                stats["forbidden sites"] += count
    print("Arbitrary residues", dict(stats))


def pair(x, y):
    return min(x, y), max(x, y)


def cycle_edges(p):
    return {pair(x, y) for x, y in zip(p, p[1:]+p[:1])}


def core():
    stats = Counter()
    for G in nx.graph_atlas_g():
        if len(G) not in (4, 5, 6) or not nx.is_connected(G):
            continue
        for a, b in combinations(G, 2):
            routes = list(nx.all_simple_paths(G, a, b))
            if max(map(len, routes)) <= 2:
                continue
            H = nx.Graph()
            for p in routes:
                nx.add_path(H, p)
            original = H.copy()
            H.add_edge(a, b)
            assert nx.is_biconnected(H)
            basis = [cycle_edges(p) for p in nx.cycle_basis(G, root=0)]
            edges = {pair(x, y) for x, y in original.edges}
            assert all(row <= edges or not row & edges for row in basis)
            basis = [row for row in basis if row <= edges]
            if not original.has_edge(a, b):
                basis.append(cycle_edges(min(routes, key=len)))
                stats["new markers"] += 1
            else:
                stats["actual markers"] += 1
            assert len(basis) == H.number_of_edges()-len(H)+1
            classes = nx.utils.UnionFind(pair(x, y) for x, y in H.edges)
            for row in basis:
                classes.union(*row)
            assert len(list(classes.to_sets())) == 1
            stats["simple source prices"] += len(routes)
    print("Threshold cores", dict(stats))


def chord_targets():
    rng, stats = Random(4071), Counter()
    for _ in range(350):
        d = rng.randrange(20, 81)
        t = rng.randrange(3, 10)
        r = max(t, int((t*d)**.5))
        chords = [(x, x+rng.randint(2, t)) for x in rng.sample(range(d-t), d//2)]
        missed = Counter()
        for off in range(r):
            for i, (x, y) in enumerate(chords):
                if (x-off)//r != (y-off)//r:
                    missed[i] += 1
        assert all(missed[i] == y-x for i, (x, y) in enumerate(chords))
        stats["retention tests"] += len(chords)
    print("Short chords", dict(stats))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    holes()
    core()
    chord_targets()
