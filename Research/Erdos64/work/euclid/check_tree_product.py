"""Literal tests for CutActivation endpoint changes and TreeProduct."""
from itertools import combinations
from collections import Counter
from random import Random
import networkx as nx

cnt = Counter()
rng = Random(649311)


def passages(g, u, start):
    def visit(path):
        for z in g[path[-1]]:
            if z in path:
                continue
            if z in u:
                yield from visit(path+[z])
            elif len(path) > 1:
                yield path+[z]
    return list(visit([start]))


def bound(g):
    d = dict(nx.all_pairs_shortest_path_length(g))
    t = 1
    for z in g:
        while True:
            more = {x for x in g if d[z][x] > t}
            if not any(d[x][z]+d[z][y] == d[x][y] for group in nx.connected_components(
                    g.subgraph(more)) for x, y in combinations(group, 2)):
                break
            t += 1
    return t


def cut(g, L, U, T):
    maxima, minima = [], []
    all_prices = {x: passages(g, U, x) for x in L}
    for mask in range(1, 1 << (len(L)-1)):
        a = {x for i, x in enumerate(sorted(L)) if mask >> i & 1}
        candidates = [p for x in a for p in all_prices[x] if p[-1] in L-a]
        assert candidates
        shortest = min(candidates, key=len)
        b = len(shortest)-1
        maxima.append(max(map(len, candidates))-1)
        minima.append(b)
        assert b <= 100*T
        # No replacement of an initial or final section of a shortest
        # transversal by an off-path exit can save.
        for i, z in enumerate(shortest[1:-1], 1):
            for y in L-set(shortest):
                f = g.subgraph((U-set(shortest)) | {z, y})
                if nx.has_path(f, z, y):
                    c = nx.shortest_path_length(f, z, y)
                    assert c >= (i if y in a else b-i)
                    cnt["virtual"] += 1
        cnt["cuts"] += 1
    assert 2*min(maxima) >= max(maxima)
    return max(maxima)


for _ in range(80):
    # K includes a true intermediate label. Its ordinary open spine sites
    # are also connected by W when the labels themselves are unavailable.
    labels = {0, 1, 2, 3}
    k = nx.Graph([(0, 4), (4, 1), (1, 5), (5, 2), (3, 5)])
    g = k.copy()
    u, w = {6, 7, 8}, {9, 10, 11}
    nx.add_path(g, [6, 7, 8])
    nx.add_path(g, [4, 9, 10, 11, 5])
    for x in sorted(labels):
        g.add_edge(x, rng.choice(sorted(u)))
        if rng.randrange(2):
            g.add_edge(x, rng.choice(sorted(u)))
        if rng.randrange(2):
            g.add_edge(x, rng.choice(sorted(w)))
    if rng.randrange(2):
        g.add_edge(6, 8)
    if rng.randrange(2):
        g.add_edge(9, 11)
    v = w | {4, 5}
    lw = set(nx.node_boundary(g, w))
    assert nx.is_connected(g.subgraph(v))
    assert set(nx.node_boundary(g, v)) == labels == set(nx.node_boundary(g, u))
    T = bound(g)
    mu = cut(g, labels, u, T)
    mv = cut(g, labels, v, T)
    mw = cut(g, lw, w, T)
    assert mv <= k.size()*(mw+1)
    up = {z: passages(g, u, z) for z in labels}
    wp = {z: passages(g, w, z) for z in lw}
    for edge in k.edges:
        f = k.copy()
        f.remove_edge(*edge)
        A = nx.node_connected_component(f, edge[0])
        B = set(k)-A
        if not lw & A or not lw & B:
            continue
        cnt["tree_cuts"] += 1
        for x in A & labels:
            for a in A & lw:
                for p in up[x]:
                    if p[-1] in A:
                        continue
                    for r in wp[a]:
                        if r[-1] in A:
                            continue
                        y, b = p[-1], r[-1]
                        tail = nx.shortest_path(k, y, b)
                        head = nx.shortest_path(k, a, x)
                        assert set(head).isdisjoint(tail)
                        z = p+tail[1:]+r[::-1][1:]+head[1:]
                        d = len(tail)+len(head)-2
                        assert z[0] == z[-1] and len(z)-1 == len(p)+len(r)-2+d
                        assert nx.is_simple_path(g, z[:-1]) and g.has_edge(z[-2], z[0])
                        assert d < k.size()
                        cnt["products"] += 1
                        cnt["zero"] += int(len(tail) == 1 or len(head) == 1)
                        cnt["extra_label"] += int(bool((set(z) & labels)-{x, y}))
assert cnt["zero"] and cnt["extra_label"]
for key in sorted(cnt):
    print(key, cnt[key])
