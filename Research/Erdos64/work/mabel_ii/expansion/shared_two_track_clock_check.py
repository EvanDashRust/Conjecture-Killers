"""Run python -B shared_two_track_clock_check.py with NetworkX."""

from itertools import combinations, pairwise, product
from random import Random
import networkx as nx

rng = Random(7437282)


def price(g, path):
    return sum(g[u][v]["weight"] for u, v in pairwise(path))


def check_marginal(g, s, t):
    # Exact residual graph after one cheapest path.
    old = nx.shortest_path(g, s, t, weight="weight")
    d = price(g, old)
    arcs = nx.DiGraph()
    for u in set(g) - {s, t}:
        if u in old:
            arcs.add_edge((u, 1), (u, 0), weight=0)
        else:
            arcs.add_edge((u, 0), (u, 1), weight=0)
    for u in g:
        for v in g[u]:
            if v != s and u != t:
                arcs.add_edge((u, 1), (v, 0), weight=g[u][v]["weight"])
    for u, v in pairwise(old):
        arcs.add_edge((v, 0), (u, 1), weight=-g[u][v]["weight"])
    raw = nx.single_source_bellman_ford_path_length(arcs, (s, 1))
    H = raw[(t, 0)]
    lam = {v: 0 for v in g}
    for i, u in enumerate(old[1:-1], 1):
        lam[u] = max(0, raw[u, 1]-raw[u, 0])
        h = g.subgraph(set(g) - {u})
        bound = nx.shortest_path_length(h, old[i-1], old[i+1], weight="weight")
        assert lam[u] <= bound
    assert d+sum(lam.values()) == H

    # Independent enumeration of cycles through s,t.
    options = sorted((price(g, path), path) for path in nx.all_simple_paths(g, s, t))
    best = 10**6
    for i, (a, q) in enumerate(options):
        if 2*a >= best:
            break
        for b, r in options[i+1:]:
            if a+b >= best:
                break
            if set(q[1:-1]).isdisjoint(r[1:-1]):
                best = a+b
                pair = (q, r)
                break
    assert best == H+d
    arrival = nx.single_source_dijkstra_path_length(
        g, s, weight=lambda a, b, attr: attr["weight"]+lam[a])
    for q in pair:
        for u, v in pairwise(q):
            assert arrival[v] == arrival[u]+lam[u]+g[u][v]["weight"]
    for u, v, w in g.edges(data="weight"):
        assert abs(arrival[u]-arrival[v]) <= w+lam[u]+lam[v]
    return max(lam.values()) > 0


def gates():
    checked = positive = 0
    for g in nx.graph_atlas_g():
        if len(g) < 5 or min(dict(g.degree).values()) < 3 or nx.node_connectivity(g) < 3:
            continue
        for u, v in g.edges():
            g[u][v]["weight"] = rng.randrange(1, 9)
        for s, t in combinations(g, 2):
            if g.has_edge(s, t):
                continue
            positive += check_marginal(g, s, t)
            checked += 1
    return checked, positive


def caps():
    # Restore the two chosen caps and the two protected links after projection.
    examples = only_one = 0
    for _ in range(150):
        T = nx.random_regular_graph(3, 10, seed=rng)
        if nx.node_connectivity(T) != 3:
            continue
        matching = sorted(nx.max_weight_matching(T, maxcardinality=True))
        rng.shuffle(matching)
        a, b, f, g = matching[:4]
        h = T.copy()
        h.remove_edge(*a)
        variants = {}
        for path in nx.all_simple_paths(h, *a):
            arcs = set(map(frozenset, pairwise(path)))
            if frozenset(b) not in arcs:
                continue
            for marked in [f, g]:
                if frozenset(marked) in arcs:
                    variants[marked] = path
        assert variants
        only_one += len(variants) == 1
        for marked, path in variants.items():
            lifted = nx.Graph()
            for u, v in pairwise(path):
                if {u, v} == set(b):
                    continue
                nx.add_path(lifted, [u, (u, v, 1), (u, v, 2), v])
            components = list(nx.connected_components(lifted))
            assert len(components) == 2
            for part in components:
                assert len(part & set(a)) == len(part & set(b)) == 1
            assert set(marked) <= set(lifted)
        examples += 1
    return examples, only_one

def composition():
    checked = exact = 0
    for k in range(1, 9):
        for twists in product((0, 1), repeat=k):
            g = nx.Graph()
            for i, turn in enumerate(twists):
                for side in (0, 1):
                    nx.add_path(g, [(i, side), ("m", i, side), (i+1, side ^ turn)])
            for side in (0, 1):
                g.add_edge("s", (0, side))
                g.add_edge("t", (k, side))
            assert nx.is_connected(g) and set(dict(g.degree).values()) == {2}
            checked += 1
    for cap in (1, 2, 3, 4, 6):
        for _ in range(10):
            sets = [{0, a, a+1} for a in (rng.randrange(cap) for _ in range(100*cap))]
            W = sum(map(max, sets))
            K = sum(len(A)-1 for A in sets)
            sums = {0}
            for A in sets:
                sums = {x+a for x in sums for a in A}
            assert set(range(12*cap*cap, W-12*cap*cap+1)) <= sums
            assert 12*cap*W <= 12*cap*cap*K
            exact += 1
    return checked, exact


if __name__ == "__main__":
    print("Optimal pairs and pairs with positive waits", gates())
    print("Independent cap sets and sets admitting just one triple", caps())
    print("Through compositions and exact nonnegative sumsets", composition())
