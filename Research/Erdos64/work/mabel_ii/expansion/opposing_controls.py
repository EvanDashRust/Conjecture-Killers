"""Deterministic local checks for opposing_blocks and crossed_stars. Python 3.12 + NetworkX."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(640824)


def outer(g, a):
    return set().union(*(set(g[v]) for v in a)) - a


def expansion(g):
    return min(F(len(outer(g, set(a))), r) for r in range(1, len(g)//2+1)
               for a in combinations(g, r))


def real_blocks(stats):
    # For every set in atlas 2-connected cubic-or-higher hosts, check
    # charging with original external labels only. Marking overlaps
    # later cannot affect the actual degree losses.
    for g in nx.graph_atlas_g():
        if len(g) < 4 or min(dict(g.degree()).values()) < 3 or not nx.is_biconnected(g):
            continue
        stats['ambient graphs'] += 1
        for size in range(1, len(g)//2+1):
            for xs in combinations(g, size):
                x = set(xs)
                b = outer(g, x)
                w = g.subgraph(x | b).copy()
                if not nx.is_connected(w) or len(w) == len(g):
                    continue
                a = expansion(w)
                stats['closed sides'] += 1
                for vertices in nx.biconnected_components(w):
                    if len(vertices) < 3:
                        continue
                    sub = g.subgraph(vertices).copy()
                    low = {v for v in sub if sub.degree(v) < 3}
                    assert len(low) <= len(b)
                    assert expansion(sub) >= a/(1+a)
                    assert all(set(g.neighbors(v)) <= set(w) for v in x)
                    stats['induced nonbridge blocks'] += 1
                    for cc in nx.connected_components(w.subgraph(set(w)-vertices)):
                        assert len(outer(w, cc)) == 1 and cc & b
                        stats['private joints charged'] += 1


def path_order(lengths, a, b, arms):
    i, j, k, l = lengths
    graph = nx.path_graph(range(i, l + 1))
    for x, hub in zip((i, j, k, l), (a, b, a, b)):
        assert arms[x] >= 1
        nx.add_path(graph, [x] + [(x, y) for y in range(arms[x]-1)] + [hub])
    return sorted(len(p)-1 for p in nx.all_simple_paths(graph, i, l))


def crossed(stats):
    for t in range(660):
        points = sorted(rng.sample(range(32), 4))
        i, j, k, l = points
        ao = {x: rng.randrange(1, 30) for x in points}
        left, right = ao[i]+ao[k], ao[j]+ao[l]
        old = l-i
        a, b, c = k-i-left, l-j-right, l-i-(k-j)-left-right
        assert a+b-c == 2*(k-j)
        assert path_order(points, 'A', 'B', ao) == sorted([old, old-a, old-b, old-c])
        for v in [201, 203, 211]:
            lam = F(v*(k-j), 2)
            dist = lambda x: min(x % lam, (-x) % lam)
            assert max(map(dist, (a, b, c))) >= F(2*(k-j), 3)
            stats['rational phase tests'] += 1
        stats['physical path systems'] += 1

    for word in product(range(3), repeat=9):
        first = {x: word.index(x)//3 for x in word}
        last = {x: 2-word[::-1].index(x)//3 for x in word}
        middle = [j for j, x in enumerate(word) if first[x] < j//3 < last[x]]
        for j, k in combinations(middle, 2):
            if word[j] == word[k]:
                stats['common hubs'] += 1
            else:
                i, l = word.index(word[k]), 8-word[::-1].index(word[j])
                assert i < j < k < l
                assert word[i] == word[k] and word[j] == word[l]
                stats['alternating pairs'] += 1
        assert all(len({i//3 for i in range(9) if word[i] == x and i not in middle}) <= 2
                   for x in set(word))
        stats['bin colorings'] += 1


def slopes(stats):
    for n in range(4, 56):
        a = F(1, 2) - F(1, 4*n)
        for r in range(1, 12):
            gamma = F(1, 4*n*r)
            power = (1-gamma)/(a-gamma)
            j = power + F(1, n)
            kappa = gamma*(j-1)
            assert 0 < gamma < a and 0 < kappa < 1
            assert j*a > 1+kappa and power-1 == (1-a)/(a-gamma)
            assert power > 2
            stats['exact slopes'] += 1


def ring(m):
    # Petersen minus a chosen edge, restored cyclically at the two ports.
    g = nx.Graph()
    r = nx.petersen_graph()
    r.remove_edge(0, 1)
    for i in range(m):
        g.add_edges_from(((i, a), (i, b)) for a,b in r.edges())
        g.add_edge((i, 1), ((i+1) % m, 0))
    return g


def control_ring(stats):
    for m in (5, 8, 13, 34):
        g = ring(m)
        assert nx.is_biconnected(g) and set(dict(g.degree()).values()) == {3}
        assert nx.girth(g) == 5
        stats['cubic rings'] += 1
        for j in range(1, m):
            x = {(i, v) for i in range(j) for v in range(10)}
            assert len(outer(g, x)) == 2
            assert sum(d < 3 for _, d in g.subgraph(x).degree()) == 2
            stats['two-label sides'] += 1
        for _ in range(125):
            x = {site for site in g if rng.random() < rng.uniform(.65, 1)}
            if len(x) <= 20:
                continue
            u = g.subgraph(x)
            # Prefix of full or partial modules up to half the selected order.
            a = set()
            for i in range(m):
                current = {(i, j) for j in range(10)} & x
                if 2*(len(a)+len(current)) > len(x):
                    break
                a.update(current)
            assert len(x)/2-10 <= len(a) <= len(x)/2
            assert len(outer(u, a)) <= 2
            stats['induced ring separators'] += 1


if __name__ == "__main__":
    assert __debug__
    stats = Counter()
    for test in crossed, real_blocks, slopes, control_ring:
        test(stats)
    for name, count in sorted(stats.items()):
        print(name, count)
