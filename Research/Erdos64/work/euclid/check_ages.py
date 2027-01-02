"""Metric, compulsory-contact and two-incidence tests for ContactAges."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx
from math import inf

rng = Random(649322)
cnt = Counter()


def links(g, z, labels, start):
    here = [start]
    def visit(v):
        for w in g[v]:
            if w in here:
                continue
            if w in labels and len(here) > 1:
                yield tuple(here + [w])
            if w in z:
                here.append(w)
                yield from visit(w)
                here.pop()
    yield from visit(start)


def test(g, colors):
    lab = set(colors)
    u = set(g)-lab
    assert nx.is_connected(g.subgraph(u))
    prices = [row for v in lab if colors[v] == 0
              for row in links(g, u, lab, v) if colors[row[-1]] == 1]
    if not prices:
        return
    age = {v: (0 if v in lab else inf) for v in g}
    for route in prices:
        for v in route:
            age[v] = min(age[v], len(route)-1)
    mx = max(map(len, prices))
    uniform = 2
    cnt["fixtures"] += 1
    jumps = nx.Graph()
    for x, y in g.subgraph(u).edges:
        if max(age[x], age[y]) == inf:
            continue
        e = {x, y}
        costs = [len(p)-1 for p in prices if any({v, w} == e for v, w in zip(p, p[1:]))]
        assert costs and max(age[x], age[y]) <= min(costs) <= max(age[x], age[y])+1
        cnt["edge_ages"] += 1
        if abs(age[x]-age[y]) >= 3:
            z = x if age[x] > age[y] else y
            assert all(e <= set(p) and abs(p.index(x)-p.index(y)) == 1
                       for p in prices if z in p and len(p)-1 == age[z])
            jumps.add_edge(x, y)
            cnt["compulsory_edges"] += 1
    assert not jumps or nx.is_forest(jumps)
    for a in range(2, mx):
        f = {v for v in g if age[v] <= a}
        off = set(g)-f
        if not off:
            continue
        cnt["hulls"] += 1
        residual = nx.Graph()
        residual.add_nodes_from(g)
        residual.add_edges_from((x, y) for x, y in g.edges if x in off or y in off)
        delta = dict(nx.all_pairs_shortest_path_length(residual))
        comp = {}
        records = []
        for z in nx.connected_components(g.subgraph(off)):
            for v in z:
                comp[v] = min(z)
            ends = set(nx.node_boundary(g, z))
            if len(ends) < 2:
                uniform = inf
                continue
            matrix = nx.Graph()
            matrix.add_nodes_from(ends)
            for c in ends:
                for r in links(g, z, ends, c):
                    d, s = r[-1], len(r)-1
                    if not matrix.has_edge(c, d) or s < matrix[c][d]["weight"]:
                        matrix.add_edge(c, d, weight=s)
                    if c in lab or age[c]+2*s > a:
                        continue
                    for route in prices:
                        if len(route)-1 > a or d not in route:
                            continue
                        assert c in route and d in u
                        i, j = route.index(c), route.index(d)
                        segment = route[min(i, j):max(i, j)+1]
                        if i > j:
                            segment = segment[::-1]
                        t = len(segment)-1
                        assert 1 <= t < s
                        assert set(segment[1:-1]).isdisjoint(r[1:-1])
                        assert age[segment[1]] >= a+3-2*s and a < age[r[1]] <= a+s-1
                        assert g.degree(c) >= 4
                        for k in range(1, t+1):
                            assert age[segment[k]] >= a+1-s-t+k
                        for w in r[1:-1]:
                            assert age[w] <= len(route)-1-t+s
                        if i < j:
                            lifted = route[:i]+r+route[j+1:]
                        else:
                            lifted = route[:j]+r[::-1]+route[i+1:]
                        assert lifted in prices and a < len(lifted)-1 <= a+s-1
                        cnt["same_pair_lifts"] += 1
                        cnt["two_incidences"] += 1
            assert nx.is_connected(matrix)
            top = max(
                attr["weight"] for i, j, attr in nx.minimum_spanning_edges(matrix))
            uniform = max(uniform, top)
            records.append((z, ends, top))
            for cutoff in range(2, a+1):
                count = sum(v in u and age[v] <= cutoff for v in ends)
                if count >= 2:
                    assert 2*(len(ends)-1)*top >= count*(a+1-cutoff)
                    cnt["tree_tours"] += 1
        if records:
            bound = max(rec[2] for rec in records)
            pay, donors = 0, set()
            for z, ends, _ in records:
                if ends & u:
                    assert any(a < age[w] <= a+bound for w in z)
                    cnt["fresh_rooms"] += 1
                early = {v for v in ends & u if age[v] <= a-2*bound}
                pay += len(early)
                donors.update(early)
            assert pay <= sum(a < age[v] < a+bound for v in u)
            assert len(donors) <= sum(a-2*bound < age[v] <= a for v in u)
            cnt["incidence_charges"] += pay
        for c, d in combinations(sorted(f), 2):
            s = delta[c].get(d, inf)
            if s == inf or (c in lab and d in lab and colors[c] == colors[d]):
                continue
            r = max(age[c], age[d])
            assert s >= a+1-r
            cnt["metric"] += 1
            walk = nx.shortest_path(residual, c, d)
            if len({comp[x] for x in walk if x in off}) > 1:
                cnt["cross_components"] += 1
            for x, y in ((c, d), (d, c)):
                if x in lab or age[x]+2*s > a:
                    continue
                assert y in u
                for p in prices:
                    if y in p and len(p)-1 <= a:
                        assert x in p and len(p)-1 >= a+1-s+abs(p.index(y)-p.index(x))
                        cnt["domination"] += 1
    if uniform < inf:
        for v in u:
            if age[v] < inf:
                assert max(age[w] for w in g[v]) <= age[v]+2*uniform+(g.degree(v)-2)*(uniform-1)
                if g.degree(v) == 3:
                    assert max(age[w] for w in g[v]) <= age[v]+2*uniform
                cnt["pointwise"] += 1


for _ in range(180):
    n = rng.randint(4, 10)
    g = nx.path_graph(n)
    for x, y in combinations(range(n), 2):
        if rng.randrange(12) == 0:
            g.add_edge(x, y)
    tags = {n+i: i % 2 for i in range(rng.randint(2, 4))}
    for x in tags:
        for z in rng.sample(range(n), rng.randint(1, 2)):
            g.add_edge(x, z)
    test(g, tags)
# Old short path A-c-B, plus a late branch c to B. A private detour
# replaces the beginning of this branch. Several detours can share c.
for d in range(1, 6):
    for f in range(1, 4):
        g = nx.Graph([(0, 1), (1, 2)])
        for i in range(f):
            a = 10+100*i
            nx.add_path(g, [1]+list(range(a, a+17))+[2])
            nx.add_path(g, [1]+list(range(a+25, a+25+d))+[a+d-1])
        test(g, {0: 0, 2: 1})
for k in sorted(cnt):
    print(k, cnt[k])
assert cnt["two_incidences"] and cnt["cross_components"]
