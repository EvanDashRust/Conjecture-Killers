"""Finite arithmetic and physical-seam controls for shared_margin.md.

These fixtures test simple-cycle and numerical identities, without claiming
that any synthetic pole or near-critical numerical datum is admissible.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

import networkx as nx

counts = Counter()
rng = Random(8040791)


def edge(u, v):
    return frozenset((u, v))


def spectrum(g, a, b):
    return Counter(len(p) - 1 for p in nx.all_simple_paths(g, a, b))


def convolve(c, d, shift=0):
    out = Counter()
    for x, u in c.items():
        for y, v in d.items():
            out[x + y + shift] += u * v
    return out


def fixture_poles():
    # Full poles have two bivalents and full internal degrees. Some of
    # these fixtures contain dyadics internally. Test only seam crossings.
    p = nx.complete_graph(4)
    p.remove_edge(0, 1)
    assert [i for i in p if p.degree(i) == 2] == [0, 1]
    q = nx.disjoint_union(p, p)
    q.add_edge(1, 4)
    g = nx.cubical_graph()
    g.remove_edge(0, 1)
    return [(p, 0, 1), (q, 0, 5), (g, 0, 1)]


def seam_test(factors):
    graph = nx.Graph()
    poles = []
    expected = Counter({0: 1})
    for i, (g, a, b) in enumerate(factors):
        assert all(g.degree(v) == 2 if v in (a, b) else g.degree(v) >= 3
                   for v in g)
        graph = nx.compose(graph, nx.relabel_nodes(g, lambda v: (i, v)))
        poles.append(((i, a), (i, b)))
        expected = convolve(expected, spectrum(g, a, b), 1)
    seams = set()
    for i, (a, b) in enumerate(poles):
        prev = poles[i - 1][1]
        assert prev != a and not graph.has_edge(prev, a)
        graph.add_edge(prev, a)
        seams.add(edge(prev, a))
    assert len(graph) == sum(len(g) for g, a, b in factors)
    assert min(dict(graph.degree).values()) >= 3
    traversals = Counter()
    for c in nx.simple_cycles(graph):
        assert len(c) == len(set(c))
        used = {edge(x, y) for x, y in zip(c, c[1:] + c[:1])} & seams
        if used:
            assert used == seams
            traversals[len(c)] += 1
    assert traversals == expected
    counts["seam_graphs"] += 1
    counts["simple_seam_cycles"] += traversals.total()


def seam_tests():
    p = fixture_poles()
    for y in p[1:]:
        assert nx.shortest_path_length(*y) >= 3
        for k in range(3):
            for aux in product(p, repeat=k):
                seam_test([y, *aux])


def allowance(s, catalog):
    return min(catalog, (1 + s).bit_length() - 1)


def gauge_budget():
    for i in range(1, 67):
        for s in range(257):
            assert 0 <= allowance(s, i) <= min(i, s)
            assert allowance(s, i) <= allowance(s+1, i)
            counts["hereditary_budgets"] += 1
        for m in range(1, i + 1):
            # A sibling of this many private vertices suffices even if
            # the physical root has zero external slack.
            assert allowance((1 << m)-1, i) == m
            assert allowance((1 << m)-2, i) == m-1
            counts["catalog_thresholds"] += 1
    # Growing occurrence indices cannot get stuck at a small catalog
    # when each finite index contributes only finitely many subblocks.
    for scale in range(2, 150):
        occ = [(i, j) for i in range(1, scale+1)
               for j in {i, 3*i, i**2, i**4}]
        for index, b in occ:
            if b > scale**2:
                assert index**2 > scale
                counts["origin_indices"] += 1


def crossing_test():
    # Every pair of opposite incidences can be used, including two at
    # one interior site. Stress arbitrary costs far above the clipping cap.
    for _ in range(4800):
        r, s = rng.randint(1, 6), rng.randint(1, 6)
        prices = [[rng.randint(2, 120) for j in range(s)] for i in range(r)]
        L = max(map(max, prices))
        a = [rng.randint(0, 4*L) for i in range(r)]
        b = [rng.randint(0, 4*L) for j in range(s)]

        def gap(x, y):
            choices = [(prices[i][j], x[i]+y[j]) for i in range(r)
                       for j in range(s)]
            return max(p+2*w for p, w in choices)-2*min(p+w for p, w in choices)

        x, y = [v-min(a) for v in a], [v-min(b) for v in b]
        assert gap(x, y) == gap(a, b)
        if max(x+y) > L:
            assert gap(x, y) > 0
            counts["automatic_weights"] += 1
        counts["weighted_shifts"] += 1

    # Project actual simple dyadics at a folded terminal in small graphs.
    for g in nx.graph_atlas_g():
        if len(g) < 4 or not nx.is_connected(g):
            continue
        if any(len(c) == 4 for c in nx.simple_cycles(g)):
            continue
        for lab in combinations(g, 3):
            h = g.subgraph(set(g)-set(lab))
            if not nx.is_connected(h) or any(not set(g[x]) & set(h) for x in lab):
                continue
            for v in lab:
                a = set(lab)-{v}
                z = sum(g.degree(i) < 3 for i in h)
                kept = h.copy()
                kept.add_nodes_from((-1, -2))
                label = {}
                for i in h:
                    for t, names in ((-1, a), (-2, {v})):
                        cand = set(g[i]) & names
                        if cand:
                            kept.add_edge(i, t)
                            label[i, t] = min(cand)
                assert sum(kept.degree(i) < 3 for i in h) <= z+3
                assert sum(kept.degree(i) < 3 and not set(kept[i]) & {-1, -2}
                           for i in h) <= z
                for c in nx.simple_cycles(kept):
                    if len(c) != 4 or -2 in c:
                        continue
                    assert -1 in c
                    j = c.index(-1)
                    assert label[c[j-1], -1] != label[c[(j+1) % len(c)], -1]
                    counts["opened_fold_cycles"] += 1
                counts["label_folds"] += 1


def scale_test():
    t = F(59, 20)
    for L in range(4, 91):
        # Numerical witnesses have q to infinity, q/d to zero.
        # Each family carries extra members far below its root scale.
        b0 = 2*(2*L)**4 + 2*L
        data = [(i, 2*i**4+i, i) for i in range(3, 3*L)]
        data.extend((i+4, 2*i*i+3*i, 3*i) for i in range(3, 3*L))
        data += [(j, 2*j**4+j, j) for j in (8*L**2, 20*L**2)]
        i, B, qB = min((z for z in data if z[1] >= b0),
                       key=lambda z: (z[2]-L)/(z[1]-t))
        eta = (qB-t)/(B-t)
        assert eta*b0 <= min(F(1, L), (3-t)/2)
        lam = F(2)/(1-eta)
        assert lam > 2 and B-lam*F(B-qB, 2) == t
        for j, b, q in data:
            if b > B:
                continue
            d = F(b-q, 2)
            w = b-lam*d
            assert w >= t
            assert (1-eta)*(w-t) == q-t-eta*(b-t)
            if b >= b0:
                assert (1-eta)*(w-t) >= (L-t)*(1-(b-t)/(B-t))
            counts["scale_bounds"] += 1

    for m in range(1, 11):
        for first in range(2*(m+1)+1):
            for total in range(2*(m+1)-first+1):
                assert total <= 2*m+2
                counts["dropped_root_charges"] += 1

    for eb in map(F, ("1/100", "1/4", "1/2", "1", "5/4", "3")):
        eps = min(F(1, 4), eb/4)
        nu = eps/(4*(2+eps))
        for k in range(1, 50):
            ds = [rng.randint(1, 10**4) for i in range(k)]
            bs = [2*d+max(3, (eb*d).__ceil__()) for d in ds]
            for bridges in range(k):
                d, b = sum(ds)+bridges, sum(bs)+bridges
                assert b >= (2+eps)*d
                assert b-2*d >= 2+nu*(b+1)
                counts["serial_margins"] += 1


if __name__ == "__main__":
    assert __debug__
    seam_tests()
    gauge_budget()
    crossing_test()
    scale_test()
    for key in sorted(counts):
        print(key, counts[key])
    print("PASS. Local identities only. No quantitative slope or order threshold inferred.")
