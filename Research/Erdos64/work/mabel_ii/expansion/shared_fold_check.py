"""Structural checks of shared_fold and accounting checks of shared_core.

Run with python -B shared_fold_check.py. The small graphs test folds only.
The price records test rational inequalities and make no physical claims.
"""
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations
from random import Random

import networkx as nx


def is_power(t):
    return t >= 2 and t & (t - 1) == 0


def dyadic_free(g):
    return not any(is_power(len(c)) for c in nx.simple_cycles(g))


def all_prices(g, H, Y):
    # Search simple paths. Two occurrences of one label would represent
    # a cycle and are not counted as an open path of this projection.
    work = [[v] for v in sorted(H)]
    while work:
        p = work.pop()
        for y in sorted(g[p[-1]]):
            if y in p:
                continue
            if y in H:
                if y > p[0] and is_power(len(p)):
                    yield (*p, y)
            elif y not in Y:
                work.append([*p, y])


def fold(g, H, Y, reverse=False):
    base = set(g) - H - Y
    s = max([2] + [len(c) for c in nx.connected_components(g.subgraph(base))])
    paths = sorted(all_prices(g, H, Y), key=lambda p: (len(p), p), reverse=reverse)
    projection = {}
    T = set(Y) - H
    for p in paths:
        if T.intersection(p[1:-1]):
            continue
        price = len(p) - 1
        assert 2 <= price <= s + 1
        h = projection.setdefault(price, nx.Graph())
        assert p[0] != p[-1] and not h.has_edge(p[0], p[-1])
        h.add_edge(p[0], p[-1])
        T.update(p[1:-1])
    assert len(T - Y) <= 4 * (s + 1) * len(H)
    for pp in projection.values():
        assert dyadic_free(pp)
        assert max(nx.core_number(pp).values()) <= 2
        assert len(pp.edges) <= 2 * len(H)
    keep = base - T
    restored = g.subgraph(keep).copy()
    y = len(g)
    restored.add_node(y)
    for x in keep:
        for v in g[x]:
            if v in H:
                assert not restored.has_edge(x, y)
                restored.add_edge(x, y)
        assert restored.degree(x) == len(set(g[x]) - T)
    assert dyadic_free(restored)
    assert not list(all_prices(g, H, T))
    assert sum(len(c) for c in nx.connected_components(restored.subgraph(keep))) == len(keep)
    return Counter({k: len(h.edges) for k, h in projection.items()}), T


def exact_fold():
    hist = Counter()
    # The cases with one or more low sites test the projection step on
    # arbitrary initial cuts. No partition constant is being estimated.
    for g in nx.graph_atlas_g():
        if len(g) < 3 or not dyadic_free(g):
            continue
        assert max(nx.core_number(g).values()) <= 2
        assert sum(dict(g.degree()).values()) <= 4 * len(g)
        hist["graphs"] += 1
        for size in range(1, len(g)):
            for labels in combinations(g, size):
                H = set(labels)
                Y = {v for v in g if (v + 2 * size) % 5 == 0}
                for cut in [set(), Y]:
                    counts, _ = fold(g, H, cut)
                    hist["trials"] += 1
                    hist["cuts meeting labels"] += bool(H & cut)
                    for k, r in counts.items():
                        hist[f"price {k}"] += r
    print("Atlas through order seven")
    for k, val in sorted(hist.items()):
        print(k, val)

    # Distinct ordinary components at three opening prices between the
    # same labels. Every original simple cycle has length 6, 10 or 12.
    g = nx.Graph()
    g.add_edges_from([(0, 2), (2, 1)])
    nx.add_path(g, [0, 3, 4, 5, 1])
    nx.add_path(g, [0, 6, 7, 8, 9, 10, 11, 12, 1])
    assert dyadic_free(g)
    naive = nx.relabel_nodes(g, {1: 0})
    assert len(naive.edges) < len(g.edges)
    assert {4, 8}.issubset({len(c) for c in nx.simple_cycles(naive)})
    p, _ = fold(g, {0, 1}, set(), reverse=True)
    assert p == {2: 1, 4: 1, 8: 1}
    print("Naive fold has a duplicate and C4, C8. Blockers charge", dict(p))

    # The large example is itself a tree. Simultaneous equal-price
    # choices can share many sites, including high-degree interior sites.
    g = nx.balanced_tree(3, 4)
    H = {v for v in g if g.degree(v) == 1}
    for order in (False, True):
        p, T = fold(g, H, set(), order)
        print("Tree projected counts", sorted(p.items()), "deleted", len(T))


def numeric_fold():
    # For D >= 2^400000 use log(2D^12) <= 1+12 log_2 D. Doubling
    # D multiplies this affine upper bound by less than two. The
    # lower endpoint proof also works between consecutive powers
    # by using the next power in the logarithm.
    q = 400000
    assert (1 << 340000) * (12 * (q + 1) + 2) + 40 <= 1 << (2*q)
    for a in range(1, 101):
        alpha = Fr(a, 100)
        for d in range(8, 101):
            gamma = alpha / d
            tau = alpha * gamma / 16
            survivors = alpha - 3*tau - 3*tau/gamma - alpha/2
            assert survivors >= alpha/4
            assert alpha/(2*gamma) >= 4
            # |H'| <= 5g/D^16 and 1/D <= tau <= 1/128.
            assert 20 * tau**16 <= tau
    print("Degree-band estimates and 9,300 rational retention checks passed")


def core_ledger():
    # Test (4)--(6) and the series summation with illustrative profile
    # constants. These are arithmetic records only. eta=1, c4=1/4096
    # and c5=3 c4/4 are used so no approximation to a root is needed.
    r = Random(31291)
    a = Fr(93, 94)
    c5 = Fr(3, 4*4096)
    c = (a-Fr(190, 256))*c5/8
    for _ in range(2500):
        b, d = r.randrange(20), r.randrange(30)
        z = max(3, b + d)
        ell = r.randrange(z, 80000)
        p = [r.randrange(257, 2**16) for _ in range(r.randrange(1, 20))]
        k = len(p)
        w = sum(max(x - 1, (x*x+4095)//4096) for x in p)
        residual = ell + r.randrange(1500)
        u = residual + w
        D = min(4*ell+4*b+3*d,
                int((a*residual+4383*b+89*(d+2*k))/3)+4*k)
        assert 3*D <= a*u+4383*b+89*d-(a-Fr(190,256))*w
        P = W = mass = 0
        for j in range(8, 18):
            kj = sum(x > 2**j for x in p)
            Lj = max(Fr(1), Fr(ell, 1+z+2*kj))
            assert kj >= Fr(D-3*d, 8)/Lj - Fr(1+z+b, 2)
            P += 4**j / Lj
            W += 4**j
            mass += 4**j * kj
            assert w >= c5 * mass
            assert (3+c*P)*D <= a*u + 4383*b+89*d + 3*c*P*d + 4*c*W*(4+2*b+d)
    print("25,000 partial-sum ledger inequalities passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    exact_fold()
    numeric_fold()
    core_ledger()
