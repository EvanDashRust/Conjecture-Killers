"""Finite checks of delayed components, incidence ranks and annular cuts.

Graphs here are geometric fixtures, not candidate minimal counterexamples.
Requires Python 3.10+ and NetworkX. No limiting estimate is tested.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import re

import networkx as nx

HERE = Path(__file__).resolve().parent
C = Counter()
RNG = Random(813816)


def ek(x, y):
    return (x, y) if x < y else (y, x)


def cycle_edges(c):
    return [ek(x, y) for x, y in zip(c, c[1:]+c[:1])]


def rank(vs):
    basis = {}
    for x in vs:
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def rank_case(X, Y):
    depth = nx.multi_source_dijkstra_path_length(X, Y, weight=lambda *args: 1)
    maxd = max(depth.values())
    parts = nx.number_connected_components(X.subgraph(Y))
    basis = [cycle_edges(c) for c in nx.cycle_basis(X)]
    bits = {ek(x,y): sum((ek(x,y) in b) << i for i,b in enumerate(basis))
            for x,y in X.edges}
    rows = {}
    h = {}
    k = {}
    for t in range(1, maxd+1):
        inside = X.subgraph(v for v in X if 1 <= depth[v] <= t)
        rows[t] = []
        for D in nx.connected_components(inside):
            bdy = [ek(x,y) for x in D for y in X[x] if y in Y]
            assert bdy
            phi = 0
            for e in bdy:
                phi ^= bits[e]
            rows[t].append((D, phi))
        h[t] = rank(v for D,v in rows[t])
        k[t] = len(rows[t])
        if t > 1:
            loss = (k[t-1]-h[t-1])-(k[t]-h[t])
            assert 0 <= loss <= k[t-1]-k[t]
            C["charged kernel losses"] += loss
            assert rank([v for D,v in rows[t-1]]+[v for D,v in rows[t]]) == h[t-1]
            C["rank filtration tests"] += 1
    assert h[maxd] == 0 and 0 <= k[1]-k[maxd]-h[1] <= parts-1
    for t in range(1, maxd):
        Dtot = sum((r-1)*(h[r-1]-h[r]) for r in range(t+1, maxd+1))
        hit = set()
        u = t
        while u <= maxd:
            for D,v in rows[u]:
                if not v:
                    continue
                witness = basis[(v&-v).bit_length()-1]
                # Replace the per-level edge count also by one contiguous
                # path in the band, as in the weak fixed-window version.
                graph = nx.Graph(witness)
                off = nx.restricted_view(graph, Y, [])
                good = False
                for piece in nx.connected_components(off):
                    if not piece & D:
                        continue
                    if max(depth[x] for x in piece) <= u:
                        continue
                    faces = {y for y in piece & D if depth[y] == 1 and any(r in Y for r in graph[y])}
                    if not faces:
                        continue
                    for first in faces:
                        route = [first]
                        while depth[route[-1]] < u+1:
                            curr = route[-1]
                            opts = [x for x in graph[curr] if x not in Y and x not in route]
                            assert len(opts) == 1
                            route.append(opts[0])
                        start = max([j+1 for j,x in enumerate(route) if depth[x] == u//2] or [0])
                        segment = route[start:-1]
                        assert len(segment) >= u/2
                        assert all(x in D and u//2 < depth[x] <= u for x in segment)
                        good = True
                        break
                    if good:
                        break
                assert good
                C["contiguous band paths"] += 1
                for ell in range(u//2+1, u+1):
                    e = next(e for e in witness if
                             ((depth[e[0]] == ell and e[0] in D and depth[e[1]] == ell-1) or
                              (depth[e[1]] == ell and e[1] in D and depth[e[0]] == ell-1)))
                    assert e not in hit
                    hit.add(e)
                    C["disjoint climbed edges"] += 1
            u *= 2
        assert t*h[t] <= Dtot <= 4*len(hit)
        if parts != 1:
            continue
        for T in range(t+1, maxd+1):
            small = X.subgraph(x for x in X if depth[x] <= T)
            bb = [cycle_edges(c) for c in nx.cycle_basis(small)]
            cols = []
            for P,_ in rows[T]:
                earlier = [Q for Q,_ in rows[t] if Q <= P]
                for Q in earlier[1:]:
                    cols.append(sum((sum((a in Y and b in Q) or (b in Y and a in Q)
                                         for a,b in c) % 2) << i for i,c in enumerate(bb)))
            assert len(cols) == rank(cols) == k[t]-k[T]
            C["retained bases at selected horizons"] += 1
    C["cuts inspected"] += 1


def rank_graphs():
    for G in nx.graph_atlas_g():
        if 3 <= len(G) <= 7 and nx.is_connected(G) and G.size() <= len(G)+4:
            for _ in range(5):
                Y = set(RNG.sample(list(G), RNG.randint(1, len(G)-1)))
                rank_case(G, Y)
    for _ in range(95):
        n = RNG.randint(10, 52)
        G = nx.cycle_graph(n)
        for _ in range(7):
            G.add_edge(*RNG.sample(range(n), 2))
        rank_case(G, {0})
        rank_case(G, {0, n//3, 2*n//3})


def fixtures():
    for trial in range(90):
        # Common inner path and several exterior components with different
        # first-depth clocks. Each is attached to the same two end labels.
        r = RNG.randint(3, 9)
        G = nx.path_graph(2*r+1)
        y = {0, 2*r}
        W = set(G)
        m = RNG.randint(2, 9)
        D = []
        for _ in range(m):
            length = RNG.randint(4, 32)
            branch = list(range(len(G), len(G)+length-1))
            nx.add_path(G, [0]+branch+[2*r])
            D.append((length//2, set(branch)))
        assert nx.is_biconnected(G)
        depth = nx.multi_source_dijkstra_path_length(G, W, weight=lambda *args: 1)
        assert {frozenset(Q) for Q in nx.connected_components(G.subgraph(set(G)-W))} == {
            frozenset(Q) for _,Q in D}
        for T, Q in D:
            assert max(depth[x] for x in Q) == T
            for j in range(T+1):
                J = G.subgraph(W | {x for x in Q if depth[x] <= j})
                assert nx.has_path(nx.restricted_view(J, [r], []), 0, 2*r) == (j >= T)
                exposures = {x for x in J if set(G[x])-set(J)}
                assert exposures <= y | {x for x in Q if depth[x] == j}
                C["individual clock exposures"] += 1
        for j in range(max(t for t,Q in D)+1):
            assert sum(sum(depth[x] == j for x in Q) for t,Q in D) == sum(
                x not in W and d == j for x,d in depth.items())
            C["staggered sphere counts"] += 1
        rank_case(G, W)
        C["shared-label components"] += m


def split_sources():
    # Explicit forests of components after dropping a label-connecting core.
    # A path from a source can end at a separator whose forward component
    # contains another source. Such separators are the exceptions of section 3.
    for _ in range(950):
        n = RNG.randrange(6, 70)
        G = nx.random_labeled_tree(n, seed=RNG.randrange(2**31))
        for _ in range(RNG.randrange(8)):
            G.add_edge(*RNG.sample(range(n), 2))
        S = set(RNG.sample(list(G), RNG.randint(1, min(16, n))))
        a = nx.number_connected_components(G.subgraph(S))
        banned = set()
        live = []
        exc = 0
        candidates = sorted(list(S))
        RNG.shuffle(candidates)
        for s in candidates:
            if s in banned:
                continue
            row = [s]
            for _ in range(RNG.randint(2, 8)):
                options = sorted(set(G[row[-1]]) - set(row) - banned - S)
                if not options:
                    break
                row.append(RNG.choice(options))
            banned.update(row)
            for j in range(1, len(row)-1):
                x = row[j]
                D = set(nx.node_connected_component(nx.restricted_view(G, [x], []), row[j+1]))
                if s in D:
                    continue
                if D & S:
                    exc += 1
                    C["exceptions at disconnected sources"] += 1
                else:
                    assert all(not (D & E) and x not in E and y not in D for y,E in live)
                    live.append((x,D))
                    C["source-free disjoint branches"] += 1
                break
        assert exc <= 5*a
        C["disconnected-source fixtures"] += 1


def refs():
    for source in ("radial_uniform_components.md", "radial_uniform_mergers.md"):
        for link in re.findall(r"\]\(([^)]+)\)", (HERE/source).read_text(encoding="utf8")):
            if "://" in link:
                continue
            name, _, anchor = link.partition("#")
            path = HERE/name
            assert path.is_file(), link
            if anchor:
                headers = (line.lstrip("# ").lower() for line in path.read_text(encoding="utf8").splitlines()
                           if line.startswith("#"))
                assert anchor in {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}, link
            C["local references"] += 1


if __name__ == "__main__":
    refs()
    rank_graphs()
    fixtures()
    split_sources()
    for label, value in sorted(C.items()):
        print(label, "=", value)
    print("PASS local activation and disjoint layer controls. No asymptotic verification.")
