"""Finite controls of the weighted split and the simultaneous label stages.

The small split trials increase theta to one and impose no cycle restrictions.
The split inequalities themselves use theta <= 1 only. The fold trials use
only dyadic-free hosts. Neither kind of trial claims an actual minimum.
"""
from collections import Counter
from decimal import Decimal as Q, getcontext
from fractions import Fraction as F
from itertools import combinations
from random import Random

import networkx as nx

from shared_fold_check import all_prices, dyadic_free

getcontext().prec = 45
RNG = Random(882432)
STAT = Counter()
MU = Q("0.5")
NU = MU / 2
EPS = Q("1e-36")
G = [None] + [1/(1+Q(i).ln()) for i in range(1, 8)]
INV = [None] + [1/Q(i).sqrt().sqrt() for i in range(1, 8)]


def vertex_split(graph):
    n = len(graph)
    N = [{*graph[x]} for x in graph]
    domain = set(graph)
    masks = [frozenset(s) for k in range(1, n+1) for s in combinations(domain, k)]
    for T, Z in ((domain, set()),
                 (domain, {RNG.randrange(n)}),
                 ({x for x in domain if RNG.randrange(4)}, set())):
        bad, W = {}, {}
        least = []
        for V in masks:
            m = len(V)
            b = len([x for x in V if x in Z or len(N[x]) < 3 or N[x] - V])
            bad[V] = b
            W[V] = INV[m] * max(Q(0), len(T & V)-MU*m+NU*m*G[m])
            if W[V] and b <= W[V] and not any(A <= V for A in least):
                least.append(V)
        for V in least:
            STAT["minimal weighted trials"] += 1
            m = len(V)
            assert nx.is_connected(graph.subgraph(V))
            assert len(T & V) >= MU*m/2
            if len(V) < n:
                STAT["proper weighted trials"] += 1
            for A in masks:
                s = len(A)
                if 2*s > m or not A < V:
                    continue
                B = (set().union(*(N[x] for x in A)) & V) - A
                y = len(B)
                r = MU*Q(2).ln()/6 * INV[m] * G[m]**2
                assert y+EPS >= r*s
                if s+y < m:
                    V1, V2 = A | B, V - A
                    assert bad[V1]+bad[V2] <= bad[V]+2*y
                    assert bad[V1]+bad[V2]+EPS >= W[V1]+W[V2]
                    assert W[V1]+W[V2]+EPS >= W[V]+INV[m]*(NU*s*(G[s]-G[m])-MU*y)
                    STAT["interior split checks"] += 1


def stages(graph, H):
    n = len(graph)
    labels, hits = [set(H)], []
    while True:
        t = set()
        for p in all_prices(graph, labels[-1], set()):
            if not t.intersection(p[1:-1]):
                t.update(p[1:-1])
        assert len(t) <= 4*(n+1)*len(labels[-1])
        assert t.isdisjoint(labels[-1])
        hits.append(t)
        if not t:
            break
        labels.append(labels[-1] | t)
    all_labels = set.union(*labels)
    # The integer charge used in the proof may be the number of labelled
    # sites in V even when V itself is chosen after the hit sets.
    for _ in range(9):
        V = {v for v in graph if RNG.randrange(4)}
        if not V & H:
            continue
        d = len(all_labels & V)
        j = next(i for i, t in enumerate(hits) if t.isdisjoint(V))
        assert j <= d
        P = labels[j] & V
        rest = V - P
        g = graph.subgraph(rest).copy()
        for x in rest:
            for v in graph[x]:
                if v in P:
                    assert not g.has_edge(x, n)
                    g.add_edge(x, n)
            assert g.degree(x) == len(set(graph[x]) & V)
        assert dyadic_free(g)
        STAT["stage "+str(j)] += 1
        if not hits[0]:
            continue
        # A short prefix can force actual deletions. Count exact degree
        # damage in V, then check the surviving incidences one by one.
        length = 1 + ((len(V) + len(H)) % (len(hits) - 1))
        masses = [sum(len(set(graph[x]) & V) for x in t & V)
                  for t in hits[:length]]
        r = min(range(length), key=lambda i: masses[i])
        assert masses[r] * length <= sum(masses) <= 4*len(V)
        deletions = V & hits[r]
        P = labels[r] & V
        assert not P & deletions
        rest = V - P - deletions
        g = graph.subgraph(rest).copy()
        for x in rest:
            for v in graph[x]:
                if v in P:
                    assert not g.has_edge(x, n)
                    g.add_edge(x, n)
        assert dyadic_free(g)
        losses = sum(len(set(graph[x]) & V) - g.degree(x) for x in rest)
        assert 0 <= losses <= masses[r]
        for x in V - all_labels:
            if set(graph[x]) & H & V:
                assert g.has_edge(n, x)
        STAT["degree payments"] += bool(deletions)
        STAT["nonzero incidence losses"] += losses > 0


def constants():
    C = 1 << 340000
    for alpha, gamma in [(F(1, 4), F(1, 16)), (F(1, 20), F(1, 256))]:
        mu = alpha/8
        theta = gamma*mu/8
        P = -((-4096*C) // (theta*mu))
        L = (P-1).bit_length()
        A = P*(1+L)
        assert 2*C*(1+24*L)*8 <= theta*mu*A
        # D is floored after the exact ninth power. Only its logarithm is
        # shown. No attempt to construct K=(4S+5)^(D+1) is needed.
        S = A**12
        D = (A**9 * theta.numerator) // theta.denominator
        assert 0 <= theta*A**9 - D < 1
        assert mu/4 >= theta/gamma
        assert mu**3/64 >= 27*theta**4
        print("alpha", alpha, "gamma", gamma, "bits of S,D", S.bit_length(), D.bit_length())
    a = F(93, 94)
    A = 256*a-190
    assert 0 < A < 64 and 4383+3*A <= 3*1525
    for m in [1, 2, 3, 512, 10**120]:
        r = A/(8*m)
        beta = a/(3+r)
        mu = F(31, 94)-beta
        assert mu > 0 and 89+3*r+A/2+2*A <= 3*1525
        assert 3-2*(F(251,188)+mu/4) == beta+mu/2


def run():
    for g in nx.graph_atlas_g():
        if len(g) < 2:
            continue
        vertex_split(g)
        if dyadic_free(g):
            for H in combinations(g, 2):
                stages(g, set(H))
    constants()
    for key, value in sorted(STAT.items()):
        print(key, value)
    assert STAT["stage 2"] > 0
    print("Weighted exposure, label stages and coefficient checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
