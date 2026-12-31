"""Local controls for marked_aperture_diameter and local_cycle_bands.

This is a finite check of arithmetic, tree pruning, signed menus, and local
incidence geometry.  No infinite-law or balanced-subdivision claim is checked.
"""

from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random
import networkx as nx

rng = Random(310141)
counts = Counter()

def mask_sum(xs):
    ret = 1
    for terms in xs:
        w = 0
        for v in terms:
            w |= ret << v
        ret = w
    return ret

def test_menus():
    # All unordered inputs of the two primitive diameters for b=3,
    # and deterministic mixed examples above that.
    for b in range(2, 17):
        primitive = [[0, 1]]
        for d in range(2, b + 1):
            for e in range(1, d):
                if gcd(e, d) == 1:
                    primitive.append([0, e, d])
        cases = [([0, 1],) * (8 * b), (primitive[-1],) * (8 * b)]
        if b <= 3:
            for i in range(8 * b + 1):
                for j in range(8 * b + 1 - i):
                    cases.append((primitive[0],) * i + (primitive[1],) * j +
                                 (primitive[-1],) * (8 * b - i - j))
        for _ in range(40):
            cases.append(tuple(rng.choices(primitive, k=8*b)))
        for case in cases:
            terms = sorted(case, key=max)
            u, v = terms[::2], terms[1::2]
            d1, d2 = sum(map(max, u)), sum(map(max, v))
            assert abs(d1 - d2) <= b
            assert 4 * (d1+1-mask_sum(u).bit_count()) <= d1
            assert 4 * (d2+1-mask_sum(v).bit_count()) <= d2
            a, z = (d1 + d2 + 3) // 4, 3 * (d1+d2) // 4
            assert z - a >= 4 * b - 1
            mask = ((1 << (z - a + 1)) - 1) << a
            assert mask_sum(terms) & mask == mask
            counts["primitive lists"] += 1

def test_thresholds():
    for L, r in product([4, 5, 7, 16, 100, 10**10], [1, 2, 4, 100, 10**10]):
        P = L**2
        ell = 10**9 * P**2
        W = 100 * ell * P
        R = 2 * r * ell * P
        K = 100 * R
        g = (4 * r + 10) * ell + 4
        assert 2*(g+5)*P < K
        assert (20*ell+5)*P < W
        assert 2*r*ell+3*ell+2 < g-2
        assert ell // 20 - 2 > 10**6 * P**2
        assert 2*P + 8*R < K
        A = P + 4 * R
        s, t = 10*A, 1000*A**2
        for d in (1, 3, 8, 10**8):
            reserve = 2 * P * (((t-1)*d)//(16*P))
            assert reserve > 2*(s+3)*A*d
            assert (s+1)*d-A*d-2*A >= 7*A*d
            assert (2*t-1)*7*A*d > (4*t+2)*A*d
            counts["growth and slot tests"] += 1
    for b in range(2, 5001):
        D = 1 << ((20000*b*b - 1).bit_length())
        width = 32 * (4*b-2)
        assert width // 2 - 1 > 12*b
        assert 2*D+40*b < 10**6*b*b
        assert D-10*b > 1024*b*10*b
        counts["checkpoint tests"] += 1

def test_ear_resets():
    # All allowed starting prices in each short-enough range.  Replacing
    # the ear past a gap with its ends unchanged would hit a forbidden price.
    for b in range(3, 55):
        D = 1 << (4*b-1).bit_length()
        for L in range(3, b+1):
            for high in range(L+1, b+1):
                old = D - high - 1
                assert old + L <= D - (high - L)
                assert old // 2 + L < D - b
                counts["ear resets"] += 1

def test_tree_pruning():
    # A binary witness tree with branching delayed to the endpoint
    # of every M-step interval, and possible deleted stars of radius one.
    for m in (2, 4, 6, 8):
        tree = nx.balanced_tree(2, 5)
        nxt = len(tree)
        for x, y in list(tree.edges):
            tree.remove_edge(x, y)
            seq = [x] + list(range(nxt, nxt+m-1)) + [y]
            nxt += m-1
            nx.add_path(tree, seq)
        dist = nx.single_source_shortest_path_length(tree, 0)
        level = {x for x in dist if dist[x] == 2*m}
        assert len(level) == 4
        for center in dist:
            deleted = {center, *tree[center]}
            if min(dist[v] for v in deleted) <= 3*m:
                continue
            unsafe = {x for y in deleted for x in level
                      if nx.shortest_path_length(tree, x, y) + 2*m == dist[y]}
            assert len(unsafe) <= 1
            counts["star pruning tests"] += 1

def test_incidence():
    for graph in nx.graph_atlas_g():
        if len(graph) < 3 or not nx.is_connected(graph):
            continue
        cycles = list(nx.simple_cycles(graph))
        for L in (3, 4, 5, 6, 7):
            if any(L <= len(c) <= 2*L for c in cycles):
                continue
            idx = nx.utils.UnionFind()
            for x, y in graph.edges:
                idx[tuple(sorted((x, y)))]
            for c in cycles:
                block = [tuple(sorted((c[i-1], c[i]))) for i in range(len(c))]
                if len(c) < L:
                    idx.union(*block)
            cells = [nx.Graph(list(edges)) for edges in idx.to_sets()]
            for C in cells:
                assert nx.diameter(C) < L
                assert len(C) == 2 or nx.is_biconnected(C)
            for A, B in combinations(cells, 2):
                assert len(set(A) & set(B)) <= 1
            counts["short-class tests"] += 1

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    test_menus()
    test_thresholds()
    test_ear_resets()
    test_tree_pruning()
    test_incidence()
    print("Local checks passed, NetworkX", nx.__version__)
    for key, value in sorted(counts.items()):
        print(key, value)
