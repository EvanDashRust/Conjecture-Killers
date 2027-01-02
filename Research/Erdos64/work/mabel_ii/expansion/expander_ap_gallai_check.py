"""Finite controls for expander_ap_gallai and expander_ap_spanner.

Run python -B expander_ap_gallai_check.py. The external path theorem and
asymptotic estimates require the written proofs.
"""
from itertools import combinations, product
from random import Random

import networkx as nx


def transversal():
    """Exact packing and hitting for small families of nonzero A paths."""
    tests = exact = pad = 0
    for G in nx.graph_atlas_g():
        n = len(G)
        if not 3 <= n <= 5 or not nx.is_connected(G):
            continue
        e = list(G.edges())
        weights = {frozenset(uv): 1 << i for i, uv in enumerate(e)}
        paths = []
        for x, y in combinations(G, 2):
            for route in nx.all_simple_paths(G, x, y):
                edge_sum = 0
                for a, b in zip(route, route[1:]):
                    edge_sum ^= weights[frozenset((a, b))]
                assert edge_sum.bit_count() == len(route)-1
                paths.append(((1 << x) | (1 << y),
                              sum(1 << v for v in route), edge_sum))
        masks = sorted(set([0, (1 << len(e))-1] +
                           [1 << j for j in range(len(e))] +
                           [(1 << j) | (1 << k)
                            for j, k in combinations(range(len(e)), 2)]))
        ordered = sorted(range(1 << n), key=int.bit_count)
        for A in ordered:
            if A.bit_count() < 2:
                continue
            for marks in masks:
                full = {s for tips, s, w in paths
                        if (tips & A) == tips and marks & w}
                clean = {s for s in full if (A & s).bit_count() == 2}
                assert all(any(z & s == z for z in clean) for s in full)
                packed = {0: 0}
                for s in sorted(clean):
                    for covered, h in list(packed.items()):
                        if not s & covered:
                            packed[covered | s] = max(
                                packed.get(covered | s, 0), h+1)
                nu = max(packed.values())
                hit = next(S for S in ordered if all(S & s for s in full))
                assert hit.bit_count() <= 2*nu
                tests += 1
                exact += (nu > 0 and hit.bit_count() == 2*nu)
                pad += len(full)-len(clean)
    return tests, exact, pad


def paths_without(edges, name, forbidden, a, b, d):
    nbr = {}
    for x, y, i, _ in edges:
        if i != name and x not in forbidden and y not in forbidden:
            nbr.setdefault(x, []).append(y)
            nbr.setdefault(y, []).append(x)
    seen = {a}
    for _ in range(d):
        bigger = {y for x in seen for y in nbr.get(x, ())}
        if b in bigger:
            return True
        if bigger <= seen:
            return False
        seen |= bigger
    return False


def spanner():
    """Small deterministic instances. Check all allowed name/vertex faults."""
    rng = Random(2710)
    total = dropped = surviving = 0
    for r in range(3):
        vertices = list(range(10))
        d = 7
        edges = []
        tests = []
        for name in range(54):
            order = rng.sample(vertices, len(vertices))
            for i in (0, 4):
                ys = order[i:i+4]
                bad = None
                for a, b in combinations(ys, 2):
                    for loss in combinations(sorted(set(vertices)-{a,b}), r):
                        if not paths_without(edges, name, set(loss), a, b, d):
                            bad = a, b, name, set(loss)
                            break
                    if bad:
                        break
                if bad:
                    edges.append(bad)
                else:
                    tests.append((name, ys))
        total += len(edges)
        dropped += len(tests)
        assert tests
        for name, ys in tests:
            for a, b in combinations(ys, 2):
                for loss in combinations(sorted(set(vertices)-{a,b}), r):
                    assert paths_without(edges, name, set(loss), a, b, d)
        for mask in range(1 << len(vertices)):
            S = {v for v in vertices if mask & (1 << v)}
            previous = set()
            retained = []
            for a, b, name, bad in edges:
                if a not in S or b not in S:
                    continue
                if not S & bad and name not in previous:
                    assert not paths_without(retained, -1, set(), a, b, d)
                    retained.append((a,b,name,bad))
                previous.add(name)
            surviving += len(retained)
    return total, dropped, surviving


def prices():
    count = 0
    for i, j, k, l in combinations(range(7), 4):
        for a, b, c, d in product((1, 4, 20, 100), repeat=4):
            ab, bc, ac, bd, cd = (a+b-j+i, b+c-k+j, a+c-k+i,
                                  b+d-l+j, c+d-l+k)
            assert ab+bc-ac == 2*b
            assert ab+cd-ac-bd == 2*(k-j)
            crossing = a+c+b+d+(k-j)-(l-i)
            assert crossing-ac-bd == 2*(k-j)
            count += 1
    return count


if __name__ == '__main__':
    print('transversals, sharp, padded paths', *transversal())
    print('stored, rejected bins, sampled edges', *spanner())
    print('tripod, four-arm and crossing tests', prices())
