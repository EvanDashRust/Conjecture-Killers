"""Rerouting and arithmetic controls for shared_intersecting_cycle.md."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from random import Random
import networkx as nx

counts = Counter()
rng = Random(409)


def partition(g, b):
    groups = []
    for C in nx.connected_components(g):
        if len(C) < b:
            groups.append(set(C))
            continue
        tree = nx.bfs_tree(g.subgraph(C), min(C))
        large = []
        while len(tree) >= b:
            depth = nx.single_source_shortest_path_length(tree, min(C))
            v = max((u for u in tree if len(nx.descendants(tree, u))+1 >= b), key=depth.get)
            chosen = {v} | nx.descendants(tree, v)
            assert b <= len(chosen) <= 1+b*max(dict(g.degree()).values())
            large.append(chosen)
            tree.remove_nodes_from(chosen)
        if tree:
            hit = next(A for A in large if nx.node_boundary(g, A) & set(tree))
            hit.update(tree)
        groups.extend(large)
    assert sum(map(len, groups)) == len(g)
    assert set().union(*groups) == set(g)
    assert all(nx.is_connected(g.subgraph(C)) for C in groups)
    return groups


for _ in range(150):
    g = nx.Graph()
    n = rng.randrange(15, 46)
    g.add_nodes_from(range(n))
    donors = set(range(n, n+18))
    b = rng.randint(3, 9)
    for i, j in combinations(range(n), 2):
        if rng.random() < 1/n:
            g.add_edge(i, j)
    parts = partition(g, b)
    ordinary = len(parts)
    donor_lists = [list(range(i, i+6)) for i in range(n, n+18, 6)]
    for path in donor_lists:
        nx.add_path(g, path)
        parts.append(set(path))
    labels = {x: i for i, C in enumerate(parts) for x in C}
    passive = {x for i, C in enumerate(parts) for x in (
        (min(C), max(C)) if i >= ordinary else (min(C),) if len(C) >= b else ()
    )}
    for i in range(n):
        for y in rng.sample(sorted(donors), rng.randrange(3)):
            g.add_edge(i, y)
    s = n+19
    g.add_edges_from((y, s) for y in donors)
    all_used = []
    for x in range(n):
        if x in passive:
            continue
        paths = list(nx.node_disjoint_paths(g, x, s, cutoff=2)) if nx.has_path(g, x, s) else []
        if len(paths) < 2:
            continue
        pp = [p[:next(j for j, v in enumerate(p) if v in donors)+1] for p in paths]
        assert set(pp[0]) & set(pp[1]) == {x}
        A = parts[labels[x]]
        if len(A) < b:
            assert all(set(p[:-1]) <= A for p in pp)
            if labels[pp[0][-1]] == labels[pp[1][-1]]:
                pp.sort(key=lambda p: p[-1])
                dest = [min(parts[labels[pp[0][-1]]]), max(parts[labels[pp[1][-1]]])]
                counts["same donor"] += 1
            else:
                dest = [min(parts[labels[p[-1]]]) if p[-1] not in passive else p[-1] for p in pp]
                counts["different donors"] += 1
            result = [p+nx.shortest_path(g.subgraph(parts[labels[p[-1]]]), p[-1], y)[1:]
                      for p, y in zip(pp, dest)]
        else:
            portions = [p[:next(j for j, v in enumerate(p) if v not in A)+1] for p in pp]
            z = min(A)
            near = set(portions[0][:-1]) | set(portions[1][:-1])
            dist = nx.single_source_shortest_path_length(g.subgraph(A), z)
            u = min(near, key=dist.get)
            approach = nx.shortest_path(g.subgraph(A), z, u)
            i = 0 if u in portions[0] else 1
            first = portions[i][:portions[i].index(u)] + list(reversed(approach))
            out = portions[1-i]
            C = parts[labels[out[-1]]]
            finish = min(passive & C, key=nx.single_source_shortest_path_length(g.subgraph(C), out[-1]).get)
            second = out + nx.shortest_path(g.subgraph(C), out[-1], finish)[1:]
            result = [first, second]
            counts["large-terminal at center" if u == x else "large-terminal on path"] += 1
        assert all(p[0] == x and p[-1] in passive and set(p[:-1]).isdisjoint(passive)
                   and nx.is_simple_path(g, p) for p in result)
        assert set(result[0]) & set(result[1]) == {x}
        used = {labels[v] for p in result for v in p}
        assert len(used) <= 3
        all_used.append((used, set().union(*map(set, result))))
    for (A, a), (B, bset) in combinations(all_used, 2):
        if A & B:
            assert nx.is_connected(g.subgraph(set().union(*(parts[i] for i in A | B))))
            counts["shared connected turns"] += 1
        else:
            assert not (a & bset)
            counts["private turns"] += 1

for i, j, k, l in combinations(range(13), 4):
    for a, b in product(range(1, 5), repeat=2):
        u = k-i-a
        v = l-j-b
        w = j-i+l-k-a-b
        assert u+v-w == 2*(k-j)
        counts["turn identities"] += 1
for J in range(1, 200):
    B = 10**5*(J+1)
    assert B//10 > 154*J+2
    assert 45*B+1 < 80*B
    assert 3005+3*B+(B+4) < 5*B
    assert -80*B+B+2+B//10+5*B < -15*B
    assert 81*B+11 < 82*B < 400*B < 600*B < 990*B
    assert 3*Fraction(12, 1000) < Fraction(1, 2)-3*Fraction(1, 20)
    assert 3*75 < 100000//20
    counts["parameter budgets"] += 1
for name, value in sorted(counts.items()):
    print(name, value)
print("OK")
