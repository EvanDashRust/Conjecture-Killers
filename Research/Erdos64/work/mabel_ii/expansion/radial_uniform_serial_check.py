"""Local triangle geometry and strict serial comparison arithmetic.

Atlas and theta controls need not have all the full-star hypotheses of the
serial application. They verify the price, simplicity and cycle conditions.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from random import Random
import re

import networkx as nx

C = Counter()
RNG = Random(8101701)


def power(n):
    return n >= 4 and n & (n-1) == 0


def prices(G, s, t):
    return {len(P)-1 for P in nx.all_simple_paths(G, s, t)}


def substitute(G, S, s, t):
    H = nx.Graph()
    H.add_nodes_from(set(G)-S)
    ports = {s: s, t: t}
    attach = {}
    for v in S:
        gadget = [(v, i) for i in range(3)]
        for q, a in zip(G[v], gadget):
            attach[v, q] = a
        if v == s or v == t:
            assert G.degree(v) == 2
            ports[v] = gadget[2]
        else:
            assert G.degree(v) == 3
        nx.add_cycle(H, gadget)
    for u, v in G.edges:
        H.add_edge(attach.get((u, v), u), attach.get((v, u), v))
    assert len(H) == len(G)+2*len(S)
    assert H.number_of_edges() == G.number_of_edges()+3*len(S)
    return H, ports[s], ports[t]


def examples():
    for G in nx.graph_atlas_g():
        if len(G) >= 3 and nx.is_biconnected(G):
            yield G
    for lens in [*product(range(2, 7), repeat=3), (8, 9, 13)]:
        if sorted(lens) != list(lens):
            continue
        G = nx.Graph()
        v = 2
        for ell in lens:
            nx.add_path(G, [0]+list(range(v, v+ell-1))+[1])
            v += ell-1
        yield G


def triangles():
    for G in examples():
        old = list(nx.simple_cycles(G))
        if any(power(len(c)) for c in old):
            continue
        ends = [v for v in G if G.degree(v) == 2]
        if len(ends) < 2:
            continue
        C["literal dyadic-free hosts"] += 1
        for s, t in combinations(ends, 2):
            if len(G) > 24 and (s, t) != (17, 28):
                continue
            routes = list(nx.all_simple_paths(G, s, t))
            d = min(len(P)-1 for P in routes)
            p = max(len(P)-1 for P in routes)
            mandatory = set.intersection(*(set(P) for P in routes if len(P) == d+1))
            M = {s, t} | {x for x in mandatory if G.degree(x) == 3}
            for j in range(1, min(len(M), 3)+1):
                for tup in combinations(M, j):
                    S = set(tup)
                    H, a, b = substitute(G, S, s, t)
                    predicted = {3}
                    for c in old:
                        m = len(S & set(c))
                        predicted.update(range(len(c)+m, len(c)+2*m+1))
                    got = {len(c) for c in nx.simple_cycles(H)}
                    assert got == predicted
                    expected = set()
                    for P in routes:
                        size = len(P)-1
                        m = len(S & set(P))
                        expected.update(range(size+m, size+2*m+1))
                    assert prices(H, a, b) == expected
                    gain = min(expected)-d
                    if len(G) > 24 and S == {0, 1}:
                        assert d == 10 and gain == 1 and not any(map(power, got))
                        C["safe detour obstruction"] += 1
                    assert (gain == j) == all(len(P)-1-d >= len(S-set(P)) for P in routes)
                    assert max(expected) <= p+2*j
                    C["triangle systems"] += 1
                    C["accepted systems"] += gain == j and not any(map(power, got))
                    C["necessary detour checks"] += gain < j
            for s1, t1 in ((s, t), (t, s)):
                for x in G[t1]:
                    if x == s1 or nx.shortest_path_length(G, s1, x) < d:
                        continue
                    H = G.copy()
                    q = max(H)+1
                    H.add_edges_from(((t1, q), (x, q)))
                    got = prices(H, s1, q)
                    assert d+1 <= min(got) <= max(got) <= p+2
                    assert any(power(len(c)) for c in nx.simple_cycles(H)) == any(
                        power(len(c)+1) for c in old if t1 in c)
                    C["single neighbor tests"] += 1


def thresholds():
    for a in range(1, 26):
        for b in range(1, 35):
            nu = F(a, 25)
            sigma = nu/(2*(2+nu))
            C0 = b
            K = 100*(C0+2)/sigma
            for _ in range(5):
                U = RNG.randint(4, 10**5)
                G = K*U/3
                assert G > 4*U
                assert sigma*G-2*U > C0*U
                assert nu*G/2 > (C0+1)*U
                assert (2+nu)*(1-sigma)*G-2*G == nu*G/2
                C["strict two-sided integer budgets"] += 1
    for i in range(3, 501):
        delta = F(1, i)
        p = delta/(1-delta)
        r = 1/(2+p)
        mu = delta/(2-delta)
        assert 2*r == 1-r*p == 1-mu and 0 < mu < delta
        assert r < F(1, 2)
        C["power improvements"] += 1


def links():
    home = Path(__file__).resolve().parent
    for link in re.findall(r"\]\(([^)]+)\)", (home / "radial_uniform_serial.md").read_text(encoding="utf8")):
        if "://" in link:
            continue
        name, _, anchor = link.partition("#")
        f = home / name
        assert f.is_file(), link
        if anchor:
            headers = (line.lstrip("# ").lower() for line in f.read_text(encoding="utf8").splitlines()
                       if line.startswith("#"))
            assert anchor in {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}, link
        C["local references"] += 1


if __name__ == "__main__":
    links()
    triangles()
    thresholds()
    assert C["safe detour obstruction"] == 1
    for label, n in sorted(C.items()):
        print(label, "=", n)
    print("PASS finite expansion, shortcut and price controls. No witness computation.")
