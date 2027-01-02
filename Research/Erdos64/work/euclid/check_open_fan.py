"""Optimal pairs, ordinary station order, and literal reversal paths."""
from itertools import combinations
from collections import Counter
import networkx as nx
out = Counter()


def test(g, x, y):
    paths = list(nx.all_simple_paths(g, x, y))
    if not paths:
        return
    t = min(map(len, paths))-1
    p = max(map(len, paths))-1
    j = min(paths, key=len)
    pos = {u: i for i, u in enumerate(j)}
    pieces = {}
    for i, path in enumerate(paths):
        hits = [r for r, v in enumerate(path) if v in pos]
        pieces[i] = []
        for a, b in zip(hits, hits[1:]):
            s, z = pos[path[a]], pos[path[b]]
            if b-a == 1 and abs(s-z) == 1:
                continue
            pieces[i].append((s, z, path[a:b+1]))
    inner = [set(w[1:-1]) for w in paths]
    options = [(len(paths[a])+len(paths[b])-2, a, b)
               for a, b in combinations(range(len(paths)), 2) if not inner[a] & inner[b]]
    if not options:
        return
    def key(opt):
        n, a, b = opt
        return n, sum(len(w)-1 for _, _, w in pieces[a]+pieces[b])
    cost, a, b = min(options, key=key)
    assert cost <= t+p+max(0, (p-t)//2-2)
    for n, x0, y0 in options:
        if n != cost:
            continue
        for i in (x0, y0):
            seq = [pos[v] for v in paths[i] if v in pos]
            assert seq == sorted(seq)
        out['minimum_pairs'] += 1

    rec = sorted(pieces[a]+pieces[b])
    assert all(c < d for c, d, _ in rec)
    assert all(c < k < d < l for (c,d,_),(k,l,_) in zip(rec, rec[1:]))
    assert all(d <= k for (_,d,_),(k,_,_) in zip(rec, rec[2:]))
    inc = sum(len(z)-1-(d-c) for c, d, z in rec)
    overlap = sum(d-k for (_,d,_),(k,_,_) in zip(rec, rec[1:]))
    assert cost == 2*t+inc
    total = 0
    for omitted in range(3):
        w = [j[0]]
        last = 0
        for i, (c, d, bypass) in enumerate(rec):
            if i % 3 == omitted:
                continue
            if c >= last:
                w += j[last+1:c+1]
            else:
                w += j[c:last][::-1]
                out['reversals'] += 1
            assert w[-1] == bypass[0]
            w += bypass[1:]
            last = d
        w += j[last+1:]
        assert nx.is_simple_path(g, w) and w in paths
        total += len(w)-1-t
    assert total == 2*inc+2*overlap
    out['tests'] += 1


for g in nx.graph_atlas_g():
    if not 3 <= len(g) <= 7 or g.size() > 10 or not nx.is_connected(g):
        continue
    for i, j in combinations(g, 2):
        if not g.has_edge(i, j):
            test(g, i, j)

# Weighted example checked by all simple cycles in its literal skeleton.
for k in range(5, 46):
    r = 2**k+2
    g = nx.Graph()
    g.add_weighted_edges_from([(0,1,r), (1,2,1), (2,3,1), (3,4,4*r-1),
                               (0,2,2*r+1), (1,3,r), (2,4,5*r)])
    def price(path):
        return nx.path_weight(g, path, 'weight')
    paths = list(nx.all_simple_paths(g, 0, 4))
    t, p = min(map(price, paths)), max(map(price, paths))
    pair = min(price(i)+price(j) for i, j in combinations(paths, 2)
               if set(i[1:-1]).isdisjoint(j[1:-1]))
    assert pair == t+p+max(0, (p-t)//2-2) == 13*r
    assert all((n := price(c+[c[0]])) & (n-1) for c in nx.simple_cycles(g))
    T = 128*2**k
    u = T-p-1
    l = (u-2)//2
    assert u == 2*l+2 and T//2 < t+l < p+u == T-1
    out['sharp_rows'] += 1
print(dict(sorted(out.items())))
