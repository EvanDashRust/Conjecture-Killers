"""Finite checks for the geometric steps in expander_ap_losses.md.
Run python -B expander_ap_losses_check.py. No arithmetic claim is tested.
"""
from itertools import combinations, permutations
from random import Random

import networkx as nx


def weight(G, p):
    return sum(G[u][v]['cost'] for u, v in zip(p, p[1:]))


def ranked():
    """Use all list pairings at rank two and all single-pair path pairs."""
    rng = Random(8249933)
    paid = [0, 0, 0]
    for G in nx.graph_atlas_g():
        if not 4 <= len(G) <= 6 or not nx.is_connected(G):
            continue
        for a, b in G.edges():
            G[a][b]['cost'] = rng.randint(1, 6)
        paths = {(a, b): list(nx.all_simple_paths(G, a, b))
                 for a, b in permutations(G, 2)}
        for A, B in [(a, b) for a, b in combinations(G, 2)
                     if not G.has_edge(a, b)][:3] + [(tuple(q[:2]), tuple(q[2:]))
                     for q in list(combinations(G, 4))[:4]]:
            lists = isinstance(A, tuple)
            choices = (sum((paths[a, b] for a in A for b in B), [])
                       if lists else paths[A, B])
            candidates = [(p, q) for p, q in combinations(choices, 2)
                          if set(p).isdisjoint(q) or
                          (not lists and set(p[1:-1]).isdisjoint(q[1:-1]))]
            if not candidates:
                continue
            old = min(choices, key=lambda p: weight(G, p))
            opt = min(candidates, key=lambda pq: sum(weight(G, p) for p in pq))
            p = max(opt, key=lambda p: weight(G, p))
            H = G.subgraph((set(G)-set(old)) | set(p))
            assert weight(G, p) == nx.shortest_path_length(
                H, p[0], p[-1], weight='cost')
            paid[int(lists)] += 1
            paid[2] += bool(set(old)-set(p))
    return paid


def extension():
    rng = Random(219833)
    count = met = supplied = 0
    for m in range(5, 28):
        X = nx.path_graph(m)
        x, b = 0, m-1
        actual = list(range(m, m+3))
        units = []
        for y in actual:
            X.add_edges_from(((x, y), (y, b)))
            for j in range(1, b):
                v = m+3+len(units)
                X.add_edges_from(((j, v), (v, y)))
                units.append((v, j, y))
        S = set(range(m))
        for y in actual:
            j = rng.randrange(1, b)
            v = next(z for z, a, t in units if (a, t) == (j, y))
            path = list(range(j+1)) + [v, y, b]
            assert nx.is_simple_path(X, path)
            assert sum(z in path for z, _, _ in units) <= 2*(1+len(actual))
            S.update(path)
        kept = [(v, j, y) for v, j, y in units if v not in S]
        assert len(units)-len(kept) <= 2*len(actual)*(1+len(actual))
        H = X.subgraph(S).copy()
        H.add_edge(x, b)
        assert nx.is_biconnected(H)
        for v, j, y in kept:
            assert set(X[v]) == {j, y} and {j, y} <= S
            path = list(range(j+1)) + [v, y, b]
            assert nx.is_simple_path(X, path)
            supplied += 1
        count += 1
        met += len(units)-len(kept)
    return count, met, supplied


def pivots():
    """Try two exposed terminal flanks, with real blocked contacts."""
    rng = Random(42109)
    moved = checked = 0
    for _ in range(100):
        m = 1000
        X = nx.path_graph(m+1)
        nx.add_path(X, [m, m+1, 0])
        U = [[m+2+40*i+j for j in range(40)] for i in range(2)]
        B = {m+1}
        links = {}
        for i, path in enumerate(U):
            nx.add_path(X, path + [m*i])
            B.update(path)
            for w in path:
                links[w] = rng.randrange(m+1)
                X.add_edge(w, links[w])
        H = X.subgraph(set(X)-B)
        assert nx.shortest_path_length(H, 0, m) == m
        lo, hi = m//10, m-m//10
        used = []
        for i, path in enumerate(U):
            target = next((w for w in path if lo <= links[w] <= hi), None)
            if target is None:
                used.append(path + [m*i])
                continue
            z = links[target]
            used.append(path[:path.index(target)+1] + [z])
            if z-lo > hi-z:
                hi = z-20
            else:
                lo = z+20
            moved += 1
        assert set(used[0]).isdisjoint(used[1]) and hi-lo >= 100
        start, end = used[0][-1], used[1][-1]
        assert not (lo <= start <= hi or lo <= end <= hi)
        active = set(range(lo,hi+1))
        circle = nx.cycle_graph(m+2)
        arc = next(p for p in nx.all_simple_paths(circle, start, end)
                   if active <= set(p))
        ref = used[0][:-1] + arc + used[1][-2::-1]
        assert nx.is_simple_path(X, ref)
        for path in used:
            assert all(links[w] not in active for w in path[:-2])
        checked += 1
    return checked, moved


if __name__ == '__main__':
    print('pairs, lists, nontrivial losses', *ranked())
    print('support tests, pieces hit, recovered paths', *extension())
    print('two-flank references, moves', *pivots())
