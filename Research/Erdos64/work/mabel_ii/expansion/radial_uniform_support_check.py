"""Controls on minimum cycle-quotient supports and all layer directions.

Uses the graph atlas and synthetic graphs only for order-free geometry.
Requires NetworkX. No quantitative threshold in the paper is evaluated.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import re
import networkx as nx

HERE = Path(__file__).resolve().parent
C = Counter()
RNG = Random(8164173)


def ek(x,y):
    return (x,y) if x < y else (y,x)


def edges(c):
    return [ek(u,v) for u,v in zip(c,c[1:]+c[:1])]


def dim(nums):
    piv = {}
    for v in nums:
        while v:
            j = v.bit_length()
            if j not in piv:
                piv[j] = v
                break
            v ^= piv[j]
    return len(piv)


def linked():
    for target in re.findall(r"\]\(([^)]+)\)", (HERE/"radial_uniform_support.md").read_text(encoding="utf8")):
        if "://" in target or target == "radial_uniform_support_check.txt":
            continue
        name, _, anchor = target.partition("#")
        p = HERE/name
        assert p.is_file(), target
        if anchor:
            headers = (x.lstrip("# ").lower() for x in p.read_text(encoding="utf8").splitlines()
                       if x.startswith("#"))
            slugs = {re.sub(r"[^\w -]+", "", x).replace(" ", "-") for x in headers}
            assert anchor in slugs, target
        C["local references"] += 1


def atlas():
    for G in nx.graph_atlas_g():
        if not (3 <= len(G) <= 6 and 3 <= G.size() <= 9):
            continue
        edge = {ek(x,y): i for i,(x,y) in enumerate(G.edges)}
        E = list(edge)
        cycles = [(c, sum(1 << edge[e] for e in edges(c))) for c in nx.simple_cycles(G)]
        if not cycles:
            continue
        distances = dict(nx.all_pairs_shortest_path_length(G))
        for _ in range(4):
            bit = RNG.randint(1,4)
            cost = {e: RNG.randrange(1 << bit) for e in E}

            def price(c):
                w = 0
                for e in edges(c):
                    w ^= cost[e]
                return w

            rows = [(c, mask, price(c)) for c,mask in cycles]
            h = dim(x for c,mask,x in rows)
            if not h:
                continue
            best = len(E)
            optimum = []
            for u in range(1, 1 << len(E)):
                size = u.bit_count()
                if size > best:
                    continue
                present = [(m,x) for c,m,x in rows if m & u == m]
                if dim(x for m,x in present) != h:
                    continue
                if size < best:
                    best = size
                    optimum = []
                optimum.append(u)
            for u in optimum:
                F = nx.Graph(e for i,e in enumerate(E) if u >> i & 1)
                assert not list(nx.bridges(F))
                assert len(F) == best-h+nx.number_connected_components(F)
                assert nx.number_connected_components(F) <= h
                C["edge-minimum support tests"] += 1
            C["nonzero quotient maps"] += 1
            for scalar in range(1, 1 << bit):
                usable = [c for c,mask,x in rows if (x & scalar).bit_count() % 2]
                if not usable:
                    continue
                d = min(map(len,usable))
                for c in usable:
                    if len(c) != d:
                        continue
                    for v in c:
                        first = min(max(distances[v].get(w, 1000) for w in q) for q in usable)
                        assert first == d//2
                        C["simultaneous minimum parity centers"] += 1


def radial():
    for _ in range(115):
        n = RNG.randint(18, 57)
        G = nx.cycle_graph(n)
        for _ in range(RNG.randint(0, 9)):
            G.add_edge(*RNG.sample(range(n),2))
        root = RNG.randrange(n)
        d = dict(nx.single_source_shortest_path_length(G, root))
        T = RNG.randint(max(2,max(d.values())//2), max(d.values()))
        W = G.subgraph(v for v in G if d[v] <= T)
        basis = [edges(c) for c in nx.cycle_basis(W)]
        for t in range(1, min(T,7)):
            used = [set() for s in range(t)]
            for r in range(T-t+1):
                initial = list(nx.connected_components(W.subgraph(x for x in W if r<d[x]<=r+t)))
                final = list(nx.connected_components(W.subgraph(x for x in W if d[x]>r)))
                keep = []
                for B in final:
                    keep.extend([A for A in initial if A <= B][1:])
                columns = []
                for A in keep:
                    tags = {ek(v,y) for v in A for y in W[v] if d[y]<=r}
                    h = sum((sum(e in tags for e in c) % 2) << i for i,c in enumerate(basis))
                    assert h
                    cols = basis[(h&-h).bit_length()-1]
                    for j in range(r+1,r+t+1):
                        step = next((v,y) for v,y in cols if
                                    (v in A and d[v]==j and d[y]==j-1) or
                                    (y in A and d[y]==j and d[v]==j-1))
                        assert step not in used[r%t]
                        used[r%t].add(step)
                        C["disjoint radial steps"] += 1
                    columns.append(h)
                assert len(columns) == len(initial)-len(final) == dim(columns)
                C["all earlier cut profiles"] += 1


if __name__ == "__main__":
    linked()
    atlas()
    radial()
    for label,value in sorted(C.items()):
        print(label, "=", value)
    print("PASS finite support and simultaneous layer geometry.")
