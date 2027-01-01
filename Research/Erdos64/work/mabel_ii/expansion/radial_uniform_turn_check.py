"""Controls for one early turn, joint quotient selection, and cut prices.

Requires NetworkX. Fixture graphs need not be dyadic-free.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from random import Random
import re

import networkx as nx


C = Counter()
RNG = Random(7017110)
HERE = Path(__file__).resolve().parent


def ek(a, b):
    return (a, b) if a < b else (b, a)


def edges(c):
    return frozenset(ek(x, y) for x, y in zip(c, c[1:]+c[:1]))


def dim(rows):
    piv = {}
    for v in rows:
        while v:
            i = v.bit_length()
            if i in piv:
                v ^= piv[i]
            else:
                piv[i] = v
                break
    return len(piv)


def all_choices(G):
    names = list(G.edges())
    choices = [(0, [], set())]
    for m in range(3, len(names)+1):
        for es in combinations(names, m):
            H = nx.Graph(es)
            if not nx.is_connected(H):
                continue
            cs = [edges(c) for c in nx.cycle_basis(H)]
            if not cs or min(dict(H.degree).values()) < 2:
                continue
            chosen = {tuple(sorted(e)) for e in H.edges}
            choices.append((m, cs, chosen))
    return choices


def blockwise():
    graphs = [nx.complete_graph(4), nx.cycle_graph(3), nx.cycle_graph(5)]
    H = nx.cycle_graph(4)
    H.add_edge(0, 2)
    graphs.append(H)
    # Independent copies of the blocks can meet at a single articulation.
    # The same labelled quotient coordinate can see more than one block.
    cache = [all_choices(G) for G in graphs]
    for _ in range(210):
        inds = RNG.choices(range(len(graphs)), k=3)
        nd = RNG.randint(1, 5)
        data = []
        for idx in inds:
            G = graphs[idx]
            coeff = {ek(*e): RNG.randrange(1 << nd) for e in G.edges}

            def image(c):
                v = 0
                for e in c:
                    v ^= coeff[e]
                return v

            data.append([(m, [image(c) for c in cs], es) for m, cs, es in cache[idx]])
        full = [a for ds in data for a in ds[-1][1]]
        target = dim(full)
        best = 100
        opt = []
        for row in product(*data):
            total = sum(k for k, vals, es in row)
            if total > best:
                continue
            vals = [a for m, items, es in row for a in items]
            if dim(vals) != target:
                continue
            if total < best:
                best = total
                opt.clear()
            opt.append(row)
        assert opt
        C["joint maps on three blocks"] += 1
        for row in opt:
            assert sum(len(vals) for m, vals, es in row) == target
            for i, (m, vals, es) in enumerate(row):
                if not m:
                    continue
                others = [a for j, (_, items, _) in enumerate(row) if j != i for a in items]
                assert dim(others + vals) - dim(others) == len(vals)
                assert all(dim(others + alt) < target for n, alt, _ in data[i] if n < m)
                C["minimal block quotient restrictions"] += 1
            C["optimal joint representatives"] += 1


def early():
    graphs = [G for G in nx.graph_atlas_g() if len(G) >= 4 and nx.is_biconnected(G) and
              G.size() <= len(G)+2]
    graphs.extend(nx.cycle_graph(ell) for ell in range(8, 33, 3))
    for G in graphs:
        allcyc = [(c, edges(c)) for c in nx.simple_cycles(G)]
        C["biconnected controls"] += 1
        for root in G:
            ds = nx.single_source_shortest_path_length(G, root)
            for r in range(2, max(ds.values())):
                verts = {v for v in ds if ds[v] <= r}
                W = G.subgraph(verts)
                for x in nx.articulation_points(W):
                    if ds[x] >= r:
                        continue
                    parts = list(nx.connected_components(nx.restricted_view(W, [x], [])))
                    for comp in parts:
                        star = {ek(x, v) for v in G[x] if v in comp}
                        act = 2*len(G)
                        for cycle, E in allcyc:
                            if len(E & star) % 2 == 0:
                                continue
                            act = min(act, max(ds[v] for v in cycle))
                            hits = sum(a in verts and b in verts for a, b in E)
                            assert hits >= 2*(r-ds[x])
                            C["real first-exit cycle charges"] += 1
                        assert r < act <= max(ds.values())
                        C["first activation tests"] += 1


def cut_geometry():
    # Nonconsecutive lower labels and partially shared supports are allowed.
    for _ in range(170):
        n = RNG.randint(9, 23)
        G = nx.cycle_graph(n)
        for _ in range(RNG.randint(1, 5)):
            G.add_edge(*RNG.sample(range(n), 2))
        cycles = [edges(c) for c in nx.simple_cycles(G)]
        names = [ek(*e) for e in G.edges]
        basis = [edges(c) for c in nx.cycle_basis(G)]
        A = set(RNG.sample(range(n), RNG.randint(4, n-1)))
        tokens = [e for e in names if (e[0] in A) != (e[1] in A)]
        foot = {e: e[0] if e[0] in A else e[1] for e in tokens}
        W = G.subgraph(A)
        ds = dict(nx.all_pairs_shortest_path_length(W))
        comp = nx.number_connected_components(W) + nx.number_connected_components(G.subgraph(set(G)-A))
        for L in range(5, 12):
            f = nx.utils.UnionFind(tokens)
            for a, b in combinations(tokens, 2):
                if ds[foot[a]].get(foot[b], n+10) <= L-2:
                    f.union(a, b)
            classes = list(f.to_sets())
            columns = [sum(((len(E & J)) % 2) << i for i, J in enumerate(classes)) for E in basis]
            assert dim(columns) >= len(classes)-comp+1
            r = (L-2)//3
            seen = set()
            for J in classes:
                near = {v for e in J for v, d in ds[foot[e]].items() if d <= r}
                assert not near & seen
                seen |= near
                for cyc in cycles:
                    if len(cyc & J) % 2:
                        assert sum(a in near and b in near for a,b in cyc) >= r
                        C["disjoint initial cut approaches"] += 1
            C["simultaneous token ranks"] += 1


def links_and_exponents():
    for f in ("radial_uniform_cut.md", "radial_uniform_turn.md"):
        for target in re.findall(r"\]\(([^)]+)\)", (HERE / f).read_text(encoding="utf8")):
            if "://" in target:
                continue
            name, _, anchor = target.partition("#")
            path = HERE / name
            assert path.is_file(), target
            if anchor:
                headers = (x.lstrip("# ").lower() for x in path.read_text(encoding="utf8").splitlines()
                           if x.startswith("#"))
                slugs = {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}
                assert anchor in slugs, target
            C["local references"] += 1
    for i in range(4, 1100):
        d = F(1, i)
        b, p = 1/(2-d), 1/(1-d)
        q = p+1
        assert q == 1/(1-b) and p == b*q
        assert q > 2 and q-1 == p and d < p
        assert (1+d)*(1-d)+d*d == 1
        C["rational power identities"] += 1


if __name__ == "__main__":
    links_and_exponents()
    blockwise()
    early()
    cut_geometry()
    for key, count in sorted(C.items()):
        print(key, "=", count)
    print("PASS finite support and cut geometry. No asymptotic estimate checked.")
