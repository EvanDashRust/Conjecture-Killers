"""Signed changes and an edge dear to every proper passage containing it."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(649330)
out = Counter()


def edge(i, j):
    return min(i, j), max(i, j)


def check(f, e):
    x, y = e
    g = f.copy()
    g.remove_edge(x, y)
    cost = {edge(i, j): rng.choice([1, 2, 3, 17, 1001, 10**10, 10**25])
            for i, j in g.edges}
    def price(p):
        return sum(cost[edge(i, j)] for i, j in zip(p, p[1:]))
    base = list(nx.all_simple_paths(g, x, y))
    allowed = {price(q) for q in base}
    k = len(allowed)
    for p in (min(base, key=price), max(base, key=price), rng.choice(base)):
        d = {price(p)-t for t in allowed}
        out["paths"] += 1
        out["negative"] += int(min(d) < 0)
        position = {z: price(p[:j+1]) for j, z in enumerate(p)}
        for z in nx.connected_components(g.subgraph(set(g)-set(p))):
            labels = sorted(nx.node_boundary(g, z), key=position.get)
            assert 3 <= len(labels) <= 20*(k+2)**3
            families = []
            savings = set()
            for u, v in combinations(labels, 2):
                links = [leg for leg in nx.all_simple_paths(g.subgraph(set(z) | {u, v}), u, v)
                         if len(leg) > 2]
                assert links
                families.extend(links)
                for leg in links:
                    ep = position[v]-position[u]-price(leg)
                    assert ep in d
                    savings.add(ep)
            assert savings-{0}
            L = max(families, key=price)
            m = price(L)
            low = {}
            for q in families:
                for i, j in zip(q, q[1:]):
                    val = edge(i, j)
                    low[val] = min(low.get(val, m), price(q))
            marker, bound = max(((edge(i, j), low[edge(i, j)]) for i, j in zip(L, L[1:])),
                                key=lambda z: z[1])
            assert bound * 10**6*(k+2)**5 >= m
            out["supports"] += 1
            for q in families:
                if marker in {edge(i, j) for i, j in zip(q, q[1:])}:
                    assert price(q) >= bound
                    out["other_contacts"] += int(set((q[0], q[-1])) != set((L[0], L[-1])))
                    out["routes_at_marker"] += 1
        # The two cover tests concern any route in R-e. Compare the
        # first arrival and last strictly-positive movement calculation.
        for w in sorted(g):
            def metric(i, j, attr):
                return cost[edge(i, j)]
            dist, paths = nx.single_source_dijkstra(g, w, weight=metric)
            for root in sorted(set(p) & set(paths)):
                for target in sorted(set(p) & set(paths)):
                    if root == target:
                        continue
                    route = paths[root][::-1]+paths[target][1:]
                    last = root
                    start = root
                    leg = [root]
                    s = 0
                    for a, b in zip(route, route[1:]):
                        s += cost[edge(a, b)]
                        if b in leg:
                            leg = leg[:leg.index(b)+1]
                        else:
                            leg.append(b)
                        if b in position:
                            change = abs(position[b]-position[last])-s
                            if change > 0:
                                # There could be a reversed common prefix
                                # in the via-w walk. Remove repeats before
                                # using it as a physical link.
                                assert not set(leg[1:-1]).intersection(position)
                                assert price(leg) <= s
                                assert abs(position[b]-position[last])-price(leg) in d
                                start = b
                                out["last_shortening"] += 1
                            last, s = b, 0
                            leg = [b]
                    assert abs(position[target]-position[start]) <= dist[target]+dist[root]
                    out["approaches"] += 1


for g in nx.graph_atlas_g():
    if len(g) < 4 or min(dict(g.degree()).values()) < 3 or nx.node_connectivity(g) < 3:
        continue
    check(g, rng.choice(sorted(g.edges)))
assert out["other_contacts"] and out["negative"] and out["last_shortening"]
for k in sorted(out):
    print(k, out[k])
