"""Independent controls for RigidFans and the saturated-child test."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(649318)
counts = Counter()


def edge(x, y):
    return tuple(sorted((x, y)))


def pairs(path):
    return [edge(x, y) for x, y in zip(path, path[1:])]


def examine(g, root, omit):
    a, b = root
    ext = g.copy()
    ext.remove_edge(*root)
    full = list(nx.all_simple_paths(ext, a, b))
    options = {edge(*e): rng.randrange(1, 8) for e in ext.edges}
    def price(path):
        return sum(options[link] for link in pairs(path))
    lengths = {price(p) for p in full}
    allowed = [p for p in full if omit not in pairs(p)]
    assert allowed
    p = max(allowed, key=price)
    cost = price(p)
    savings = {cost-n for n in lengths}
    if min(savings) < 0:
        counts["negative"] += 1
    counts["systems"] += 1
    # No two different links have constant exterior price on all routes
    # through the individual link and no common through route.
    ext_price, together = defaultdict(set), set()
    for route in full:
        path_edges = pairs(route)
        for e in path_edges:
            ext_price[e].add(price(route)-options[e])
        for e, f in combinations(path_edges, 2):
            together.add(tuple(sorted((e, f))))
    for e, f in combinations(ext_price, 2):
        if tuple(sorted((e, f))) not in together:
            assert max(len(ext_price[e]), len(ext_price[f])) > 1
            counts["incompatible"] += 1
    # Each priced skeleton cycle costs at most twice the full maximum.
    # Enumerate all paths in the MUCH smaller unweighted test subset.
    for x, y in combinations(g, 2):
        if len(g) > 6 or rng.randrange(6):
            continue
        for path in nx.all_simple_paths(g, x, y):
            assert sum(options.get(link, 0) for link in pairs(path)) <= 5*max(lengths)
            counts["path_caps"] += 1

    for spine in (p, p[::-1]):
        n = len(spine)
        coords = [0]
        for e in pairs(spine):
            coords.append(coords[-1]+options[e])
        links = []
        used = set(spine)
        off = list(nx.connected_components(ext.subgraph(set(g)-used)))
        for i, j in combinations(range(n), 2):
            u, v = spine[i], spine[j]
            if j > i+1 and ext.has_edge(u, v):
                links.append((i, j, [u, v], ("pair", i, j)))
            for z, c in enumerate(off):
                f = ext.subgraph(c | {u, v})
                for route in nx.all_simple_paths(f, u, v):
                    if len(route) > 2:
                        links.append((i, j, route, ("component", z)))
        for i, j, route, support in links:
            assert coords[j]-coords[i]-price(route) in savings
        for h in range(1, n):
            fans = [L for L in links if L[1] == h]
            if not fans:
                continue
            last = max(L[0] for L in fans)
            incoming = [L for L in links if L[1] < h]
            # Take the extreme span of every support.
            grouped = defaultdict(list)
            for record in incoming:
                grouped[record[3]].append(record)
            subset = [max(group, key=lambda r: r[1]-r[0]) for group in grouped.values()]
            assert all(any(a <= l and r <= b for a, b, _, _ in subset)
                       for l, r, _, _ in incoming)
            missing = [i for i in range(last) if not any(l < i < r for l, r, _, _ in subset)]
            t = max(missing, default=0)
            if t:
                through = [L for L in links if t < L[0] < h < L[1]]
                assert through
                counts["external"] += 1
                for w, v, way, z in through:
                    for fan, other in combinations(fans, 2):
                        i, _, first, fi = fan
                        j, _, second, fj = other
                        if not (i < j <= t and len({fi, fj, z}) == 3):
                            continue
                        walk = (spine[:i] + first + second[-2::-1]
                                + spine[j+1:w] + way + spine[v+1:])
                        assert nx.is_simple_path(ext, walk)
                        s1 = coords[h]-coords[i]-price(first)
                        s2 = coords[h]-coords[j]-price(second)
                        sw = coords[v]-coords[w]-price(way)
                        target = s1+s2+sw-2*(coords[h]-coords[j])
                        assert cost-price(walk) == target and target in savings
                        counts["external_switch"] += 1
            if t+1 >= last:
                continue
            cover = subset[:]
            rng.shuffle(cover)
            for L in list(cover):
                if all(any(r != L and r[0] < x < r[1] for r in cover)
                       for x in range(t+1, last)):
                    cover.remove(L)
            cover.sort()
            assert all(x[0] < y[0] < x[1] < y[1] for x, y in zip(cover, cover[1:]))
            assert all(x[1] <= y[0] for x, y in zip(cover, cover[2:]))
            counts["chains"] += 1
            for l, r, detour, z in cover:
                for i, _, offer, w in fans:
                    if not (l < i < r and z != w):
                        continue
                    walk = (spine[:l]+detour+spine[r-1:i:-1]+offer+spine[h+1:])
                    assert nx.is_simple_path(ext, walk)
                    d1 = coords[r]-coords[l]-price(detour)
                    d2 = coords[h]-coords[i]-price(offer)
                    val = d1+d2-2*(coords[r]-coords[i])
                    assert cost-price(walk) == val and val in savings
                    if omit in pairs(walk):
                        counts["using_omission"] += 1
                    counts["internal_switch"] += 1


# All rooted omissions through order five and a seeded sample on the
# larger graphs of the atlas. The expansion weights need no dyadic guard.
for g in nx.graph_atlas_g():
    if len(g) < 4 or min(dict(g.degree()).values()) < 3 or nx.node_connectivity(g) < 3:
        continue
    if len(g) == 7 and rng.randrange(5):
        continue
    es = [edge(*e) for e in g.edges]
    for e in es if len(g) <= 5 else rng.sample(es, 1):
        om = [f for f in es if f != e]
        for f in ([None]+om if len(g) <= 5 else [None, rng.choice(om)]):
            examine(g, e, f)
# A large wheel provides actual high-degree fan tests, in both orientations.
for size in (8, 10, 14):
    f = nx.wheel_graph(size)
    examine(f, (1, 2), edge(0, size-1))
    examine(f, (0, 1), edge(2, 3))
for label in sorted(counts):
    print(label, counts[label])
assert counts["internal_switch"] and counts["using_omission"]
