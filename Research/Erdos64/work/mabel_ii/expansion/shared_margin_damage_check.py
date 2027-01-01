"""Independent checks for the local signed controls. No graph input is inferred."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

import networkx as nx

rng = Random(748804)
counts = Counter()


def arithmetic():
    for delta in (F(1, 20), F(1, 1000), F(1, 10**10)):
        for K in (100, 10**6):
            for u, v, h in product(range(7), repeat=3):
                for j in ([0] if not v else [v, v+9, 3*v+1]):
                    z = j+h
                    # Worst possible private bridge cost.
                    s = F(5, 2)*u-K*j+1-(1+delta)*(u+v+1+h)
                    assert s >= -(K+4)*z-delta
                    if z:
                        assert s >= -(K+4)*z
                    elif u:
                        assert s >= 1
                    # Connected chain without terminal leaves until paid for.
                    a = h + rng.randrange(3)
                    if u+v+a:
                        c = F(5, 2)*u-K*j-(1+delta)*(u+v-1+a)
                        assert c >= -(K+2)*(j+a)
                    counts["bridge_charges"] += 1
    for gamma in (F(1, 8), F(1, 1000), F(1, 10**7)):
        for J, a in product((1, 200, 10**40), (F(1), F(1, 5), F(1, 10**30))):
            c2 = 1+12/a
            kappa = gamma/(24*c2)
            pairs = (1+2*(96/a+1))/(2*a)
            # Any higher number must exceed the original integer width.
            assert 2*a*(int(pairs)+1) - 2*(96/a+1) > 1
            c3 = 2*(int(pairs)+1) + (int(4/kappa+12*c2)+1)*(4+(4/kappa).__ceil__().bit_length())
            eta = gamma/(64*(J+1))
            B = (64*(c3+1)/gamma).__ceil__()
            rho = min(gamma/8, eta/(10**4*(B+1)))
            assert (J+1)*eta+F(c3+1, B) <= gamma/16
            assert (1+gamma)*(1-gamma/16) > 1+rho+3*c2*kappa
            for _ in range(150):
                R = rng.randint(1, 10000)
                T = R+rng.randint(0, 10000)
                d = ((T+rng.randint(0, 10**4))/rho).__ceil__()
                h = 4*B*T
                r = int(eta*d/(100*h))
                assert h <= eta*d/2000 and r >= eta*d/(200*h)
                assert (d+1)//h-1 >= 2*r
                assert ((d+1+h-1)//h)-1 <= F(d, B*T)
                assert rho*d + eta*d/2 + 2*h*r + 3*h <= eta*d
                assert (T-R+c3*R)*F(d, B*T) <= F((1+c3)*d, B)
                counts["band_parameters"] += 1


def minimum_cut(graph, source, target):
    # Allow endpoints in the cut. In/out splitting encodes unit vertex cost.
    h = nx.DiGraph()
    for x in graph:
        h.add_edge((x, 0), (x, 1), capacity=1)
    large = len(graph)+1
    for x, y in graph.edges:
        h.add_edge((x, 1), (y, 0), capacity=large)
        h.add_edge((y, 1), (x, 0), capacity=large)
    for x in source:
        h.add_edge('s', (x, 0), capacity=large)
    for x in target:
        h.add_edge((x, 1), 't', capacity=large)
    value, (a, b) = nx.minimum_cut(h, 's', 't')
    cut = {x for x in graph if (x, 0) in a and (x, 1) in b}
    assert len(cut) == value
    # Independent brute force checks on the small bands.
    if len(graph) <= 10:
        for j in range(value):
            for small in combinations(graph, j):
                h = graph.subgraph(set(graph)-set(small))
                assert any(c & source and c & target for c in nx.connected_components(h))
        counts["brute_cuts"] += 1
    return cut


def band_fixture(n, bands, margin):
    # Spine vertices are named by indices, with extra vertices attached
    # by edges joining equal or successive layers. All layers are true.
    d = n*bands-1
    g = nx.path_graph(d+1)
    layers = [{i} for i in range(d+1)]
    for i in range(1, d+1):
        for j in range(rng.randrange(3)):
            v = (i, j)
            layers[i].add(v)
            lower = sorted(layers[i-1], key=str)
            g.add_edge(v, rng.choice(lower))
    for i, layer in enumerate(layers):
        close = layer | (layers[i-1] if i else set())
        for x, y in combinations(sorted(close, key=str), 2):
            if rng.randrange(10) == 0:
                g.add_edge(x, y)
    height = nx.single_source_shortest_path_length(g, 0)
    assert all(height[v] == i for i, layer in enumerate(layers) for v in layer)
    low = {v for v in g if g.degree(v) < 3}
    marked = set()
    fixed = []
    for i in range(bands):
        a, b = n*i, n*i+n-1
        section = set(range(a, b+1))
        band = g.subgraph(set().union(*layers[a:b+1]))
        source = set(range(a+margin, b-margin+1))
        target = layers[a] | layers[b]
        cut = minimum_cut(band, source, target)
        sites = set(section)
        for comp in nx.connected_components(band.subgraph(set(band)-cut)):
            if comp & source:
                assert not comp & target
                sites.update(comp)
                sites.update(cut & {w for x in comp for w in band[x]})
        f = g.subgraph(sites)
        assert nx.is_connected(f)
        assert not marked & sites
        marked.update(sites)
        assert set(range(d+1)) & sites == section
        assert {x for x in f if f.degree(x) != g.degree(x)} <= cut | (section-source)
        assert sum(f.degree(x) < 3 for x in f) <= len(low & sites)+len(cut)+2*margin
        assert nx.shortest_path_length(f, a, b) == b-a
        # Test independently chosen actual simple paths across the band.
        walk = list(nx.shortest_path(f, a, b))
        bad = list(zip(walk, walk[1:]))
        if rng.randrange(2):
            h = f.copy()
            h.remove_edge(*rng.choice(bad))
            if nx.has_path(h, a, b):
                walk = nx.shortest_path(h, a, b)
        fixed.extend(walk)
        counts["physical_bands"] += 1
    assert nx.is_simple_path(g, fixed)
    counts["assembled_paths"] += 1
    if len(fixed) > d+1:
        counts["longer_assemblies"] += 1


if __name__ == "__main__":
    assert __debug__
    arithmetic()
    for _ in range(400):
        n = rng.randint(4, 13)
        bands = rng.randint(2, 7)
        band_fixture(n, bands, rng.randint(1, (n-1)//2))
    for key, value in sorted(counts.items()):
        print(key, value)
    print("PASS. Arithmetic and physical bands only. No claim of asymptotic verification.")
