"""Run python -B shared_cubic_load_check.py with NetworkX."""
from random import Random
from itertools import combinations
import networkx as nx

rng = Random(73907)


def square_free(g):
    return all(len(set(g[v]) & set(g[u])) <= 1 for v, u in combinations(g, 2))


def check(g, exhaustive=True):
    nodes = list(g)
    c = {u: sum(g.degree(v) == 3 for v in g[u]) for u in nodes}
    low = {v for v in nodes if g.degree(v) < 3}
    cap = {u: c[u]+len(low)+9 for u in nodes}
    targets = (range(1 << len(g)) if exhaustive else
               [rng.getrandbits(len(g)) for _ in range(50)])
    cuts = 0
    for mask in targets:
        A = {v for i, v in enumerate(nodes) if mask >> i & 1}
        need = sum(max(0, min(g.degree(v), 3)-len(set(g[v])-A)) for v in nodes)
        assert need <= sum(cap[a] for a in A)
        two = {v for v in set(nodes)-A if len(set(g[v]) & A) >= 2}
        assert len(two) <= 2*len(A)
        new_low = {v for v in set(nodes)-A if len(set(g[v])-A) < 3}
        assert len(new_low) <= len(low)+2*len(A)+sum(c[a] for a in A)
        cuts += 1
    d = nx.DiGraph()
    for v in nodes:
        d.add_edge("s", (v, 0), capacity=min(g.degree(v), 3))
        d.add_edge((v, 1), "t", capacity=cap[v])
        for u in g[v]:
            d.add_edge((v, 0), (u, 1), capacity=1)
    total, flow = nx.maximum_flow(d, "s", "t")
    assert total == sum(min(g.degree(v), 3) for v in nodes)
    h = nx.Graph()
    h.add_nodes_from(nodes)
    for v in nodes:
        for u in g[v]:
            if flow[(v, 0)][(u, 1)]:
                h.add_edge(v, u)
    keep = []
    if len(g) >= 2 and nx.is_connected(g):
        x, y = rng.sample(nodes, 2)
        least = nx.shortest_path(g, x, y)
        best = max(nx.all_simple_paths(g, x, y), key=len) if exhaustive else least
        keep = [least, best]
        for path in keep:
            nx.add_path(h, path)
    for path in keep:
        assert nx.is_simple_path(h, path)
    for v in nodes:
        assert min(3, g.degree(v)) <= h.degree(v) <= c[v]+len(low)+16
    return cuts, len(keep)


def large(k):
    g = nx.Graph()
    for u, v in combinations(range(k), 2):
        nx.add_path(g, [u, (u, v), (v, u), v])
    return g


if __name__ == "__main__":
    sample = [g for g in nx.graph_atlas_g() if len(g) and square_free(g)]
    totals = [check(g) for g in sample]
    totals += [check(large(k), exhaustive=False) for k in (6, 9, 12)]
    print("Graphs checked", len(totals))
    print("Cuts and retained paths", tuple(map(sum, zip(*totals))))
