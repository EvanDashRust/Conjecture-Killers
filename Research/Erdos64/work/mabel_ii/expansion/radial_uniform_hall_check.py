"""Finite controls for the strict integer rank bill and crossing bypasses.

Run with Python 3.10+ and NetworkX. The example is a ring of six private
positive regions and an exterior return, with every other positive region
visited on each chosen bypass. It is dyadic-free by its block prices.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil
from pathlib import Path
import re

import networkx as nx


C = Counter()
HERE = Path(__file__).resolve().parent


def references():
    for stem in ("radial_uniform_hall", "radial_uniform_activation"):
        for target in re.findall(r"\]\(([^)]+)\)", (HERE / (stem+".md")).read_text(encoding="utf8")):
            if "://" in target:
                continue
            name, _, anchor = target.partition("#")
            f = HERE / name
            assert f.is_file(), (stem, target)
            if anchor:
                headers = (x.lstrip("# ").lower() for x in f.read_text(encoding="utf8").splitlines()
                           if x.startswith("#"))
                slugs = {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}
                assert anchor in slugs, (stem, target, slugs)
            C["local references"] += 1


def binary_spaces():
    for r in range(1, 4):
        # A basis of the hypothetical code turns each coordinate into
        # a binary functional. Sum all equal coordinates into its integer weight.
        axes = range(1, 1 << r)
        rows = [[i for i, x in enumerate(axes) if (x & a).bit_count() % 2] for a in axes]
        bound = {m: max(r-s+ceil((2-F(1, 2**(s-1)))*m) for s in range(1, r+1))
                 for m in range(1, 40)}
        for w in product(range(-1, 5), repeat=len(axes)):
            C["integer functional weight lists"] += 1
            d = min(sum(w[i] for i in row) for row in rows)
            if d <= 0:
                continue
            assert sum(w) >= bound[d]
            C["strict positive lists"] += 1
            if min(w) < 0:
                C["signed strict lists"] += 1
            if d >= 3:
                assert sum(w) >= r + 2 + (r >= 2)
                C["three-unit margins"] += 1
                C["three-unit equality"] += sum(w) == r + 2 + (r >= 2)


def physical_ring():
    # At every terminal pair use C3, C3, C5 in series. Each pair of
    # contacts is adjacent in its corresponding polygon.
    n = 6
    G = nx.Graph()
    terminals = list(range(n+1))
    regions = []
    open_sites = set()
    code = n+1
    price_sums = Counter({0: 1})
    for j in range(n):
        R = nx.Graph()
        start = j
        for length in (3, 3, 5):
            finish = j+1 if length == 5 else code
            code += length != 5
            interior = list(range(code, code+length-2))
            code += len(interior)
            nx.add_cycle(R, [start, finish] + interior)
            start = finish
        prices = Counter(len(P)-1 for P in nx.all_simple_paths(R, j, j+1))
        assert set(prices) == set(range(3, 9))
        assert {len(c) for c in nx.simple_cycles(R)} == {3, 5}
        new = Counter()
        for x, a in price_sums.items():
            for y, b in prices.items():
                new[x+y] += a*b
        price_sums = new
        open_sites.update(set(R) - {j, j+1})
        regions.append(R)
        G.update(R)
        C["actual independent passages"] += sum(prices.values())

    # Every nonlocal cycle traverses the ring and takes one passage per
    # region. The exterior return is the only remaining link.
    P = [n] + list(range(code, code+14)) + [0]
    nx.add_path(G, P)
    assert len(P)-1 == 15
    assert {15+x for x in price_sums} == set(range(33, 64))
    assert all((x+15) & (x+14) for x in price_sums)
    C["dyadic-free ring choices"] = sum(price_sums.values())
    allowed = []
    for i in range(n):
        F = G.copy()
        F.remove_edges_from(regions[i].edges)
        F.remove_nodes_from(set(regions[i]) - {i, i+1})
        route = nx.shortest_path(F, i, i+1)
        assert len(route) == len(set(route))
        for j, R in enumerate(regions):
            if j != i:
                assert (set(R)-{j, j+1}) & set(route)
                C["other open regions on bypass"] += 1
        allowed.append(set(route[1:-1])-open_sites)

    M = G.subgraph(set(G)-open_sites).copy()
    M.add_edges_from(zip(terminals, terminals[1:]))
    assert len(M) == 21 == n*(1+2)+3
    assert nx.is_biconnected(M) and nx.is_biconnected(G)
    C["tight projected exterior vertex bills"] += 1
    for ds in product((0, 1, 2, 3), repeat=n):
        choices = []
        wants = []
        for i, mask in enumerate(ds):
            extra = {i+a for a in range(2) if mask & (1 << a)}
            choices.append(allowed[i] | extra)
            wants.append(2-1+len(extra))
        for mask in range(1, 1 << n):
            J = {i for i in range(n) if mask & (1 << i)}
            count = len(set().union(*(choices[i] for i in J)))
            demand = sum(wants[i] for i in J)
            assert count >= demand + 3 + 3*(n-len(J))
            C["Hall subfamily and endpoint controls"] += 1
    # Remove any three vertices for the largest demands and explicitly
    # realize a matching in all C(21,3) cases.
    from itertools import combinations
    for forbidden in combinations(M, 3):
        demands = [("d", j, i) for j in range(n) for i in range(3)]
        graph = nx.Graph()
        graph.add_nodes_from(demands)
        for d in demands:
            graph.add_edges_from((d, v) for v in choices[d[1]] if v not in forbidden)
        m = nx.bipartite.maximum_matching(graph, top_nodes=demands)
        assert all(d in m for d in demands)
        assert len(set(m[d] for d in demands)) == 3*n
        C["full three-site forbidden allocations"] += 1


def scales():
    for u in range(2, 125):
        delta = F(1, u+1)
        p = delta/(1-delta)
        for j in range(100):
            a, s = p*j/100, delta*j/100
            assert (1-delta)*p == delta
            assert a < p and 1+s-delta < 1
            assert (1+s)*(1-delta)+s*delta == 1+s-delta
            assert 1+(1-s) == 2-s > 1+s
            C["activation and tail exponent rows"] += 1


if __name__ == "__main__":
    references()
    binary_spaces()
    physical_ring()
    scales()
    for label, count in sorted(C.items()):
        print(label, "=", count)
    print("PASS strict bills, real crossing example, and finite exponent checks.")
