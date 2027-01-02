"""Physical witnesses for both weight formulas and the state-triple count."""
from itertools import combinations
from collections import Counter
from random import Random
import networkx as nx

rng = Random(649329)
out = Counter()


def key(u, v):
    return min(u, v), max(u, v)


def check(g, x, y):
    root = key(x, y)
    working = g.copy()
    working.remove_edge(x, y)
    weight = {key(i, j): rng.choice([1, 2, 3, 10**10+1, 10**40+7])
              for i, j in working.edges}
    def price(path):
        return sum(weight[key(i, j)] for i, j in zip(path, path[1:]))
    allowed = {price(p) for p in nx.all_simple_paths(working, x, y)}
    shores = []
    rest = sorted(set(g)-{x, y})
    for size in range(1, len(rest)):
        for add in combinations(rest, size):
            s = {x, *add}
            if nx.cut_size(g, s) == 3:
                shores.append(s)
    assert all(a < b for a, b in zip(shores, shores[1:]))
    assert len(shores)+1 <= 3*len(allowed)
    out["tests"] += 1
    if shores:
        out["proper_cuts"] += len(shores)
        return
    # Directly enumerate the endpoint-disjoint approaches for each cycle.
    verified = set()
    for c in nx.simple_cycles(g):
        if y in c:
            continue
        off = set(g)-set(c)
        if g.subgraph(c).size() != len(c) or not nx.is_connected(g.subgraph(off)):
            continue
        cyc = c+c
        total = price(c+[c[0]])
        links = {}
        for u in c:
            for z in (x, y):
                if z == u:
                    links[u, z] = [[u]]
                elif z in c:
                    links[u, z] = []
                else:
                    links[u, z] = list(nx.all_simple_paths(working.subgraph(off | {u}), u, z))
        arcs = {}
        for u, v in combinations(c, 2):
            ways = [(p, q) for a, b in ((u, v), (v, u)) for p in links[a, x]
                    for q in links[b, y] if set(p).isdisjoint(q)]
            if not ways:
                continue
            p, q = ways[0]
            i, j = c.index(p[0]), c.index(q[0])
            if j < i:
                j += len(c)
            first = cyc[i:j+1]
            other = cyc[j:len(c)+i+1][::-1]
            both = [p[::-1][:-1]+part+q[1:] for part in [first, other]]
            assert all(nx.is_simple_path(working, t) and price(t) in allowed for t in both)
            arcs[p[0], q[0]] = price(both[0])-price(both[1])
            arcs[q[0], p[0]] = -arcs[p[0], q[0]]
            out["through_pair"] += 1
        for i, a in enumerate(c):
            b = c[(i+1) % len(c)]
            if x in (a, b):
                continue
            verified.add(key(a, b))
            third = next((w for w in c if (w, a) in arcs and (w, b) in arcs), None)
            if third is not None:
                assert 2*weight[key(a, b)] == arcs[third, b]-arcs[third, a]
                out["differences"] += 1
            else:
                assert (a, b) in arcs
                for sub in combinations(c, 4):
                    edges = list(zip(sub, sub[1:]+sub[:1]))
                    if all(e in arcs for e in edges):
                        aggregate = sum(arcs[e] for e in edges)
                        assert aggregate == -2*total
                        assert 4*weight[key(a, b)] == 2*arcs[a, b]-aggregate
                        out["four_arcs"] += 1
                        break
                else:
                    raise AssertionError("no four-arc certificate")
    assert all(key(i, j) in verified for i, j in g.edges if not {i, j} & {x, y})


for g in nx.graph_atlas_g():
    if len(g) < 4 or min(dict(g.degree()).values()) < 3 or nx.node_connectivity(g) < 3:
        continue
    edges = sorted(g.edges)
    for x, y in (edges if len(g) <= 6 else rng.sample(edges, 1)):
        check(g, x, y)
check(nx.complete_bipartite_graph(3, 3), 0, 3)
# Long strips formed by gluing K4 pieces. The two connectors and the
# marker constitute a three-cut between successive two-vertex bands.
for n in range(2, 11):
    g = nx.Graph([(0, 1)])
    for i in range(n):
        u = 2+2*i
        g.add_edge(u, u+1)
        if i:
            g.add_edges_from([(u-2, u), (u-1, u+1)])
        else:
            g.add_edges_from([(0, u), (0, u+1)])
        if i+1 == n:
            g.add_edges_from([(1, u), (1, u+1)])
    assert nx.node_connectivity(g) == 3
    g.remove_edge(0, 1)
    for _ in range(10):
        cost = {key(u, v): rng.randrange(1, 10) for u, v in g.edges}
        distinct = {sum(cost[key(u, v)] for u, v in zip(path, path[1:]))
                    for path in nx.all_simple_paths(g, 0, 1)}
        assert n <= 3*len(distinct)
        out["strip_assignments"] += 1
assert out["differences"] and out["four_arcs"] and out["proper_cuts"]
for name in sorted(out):
    print(name, out[name])
