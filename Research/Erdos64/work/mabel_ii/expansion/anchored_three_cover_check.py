"""Finite controls for the anchored vertex cover."""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

rng = Random(700304)
counts = Counter()


def returns():
    for G in nx.graph_atlas_g():
        if len(G) < 4 or nx.node_connectivity(G) < 3:
            continue
        for m in range(3, len(G)):
            for C in combinations(G, m):
                for W in nx.connected_components(G.subgraph(set(G)-set(C))):
                    T = set(nx.node_boundary(G, W))
                    assert len(T) >= 3
                    H = nx.Graph(G.subgraph(W))
                    for gate in sorted(T)[:2]:
                        destinations = {e: set() for e in H.edges}
                        J = H.copy()
                        J.add_edges_from((gate, x) for x in W if G.has_edge(x, gate))
                        for x in J[gate]:
                            destinations[gate, x] = set()
                        for r in T-{gate}:
                            K = J.copy()
                            K.add_edges_from((r, x) for x in W if G.has_edge(x, r))
                            for P in nx.all_simple_paths(K, gate, r):
                                for edge in zip(P, P[1:]):
                                    if edge in destinations:
                                        destinations[edge].add(r)
                                    elif edge[::-1] in destinations:
                                        destinations[edge[::-1]].add(r)
                        assert all(len(D) >= 2 for D in destinations.values())
                        counts["gates"] += 1
                        counts["marked edges with two exits"] += len(destinations)


def weave():
    order = list(range(24))
    for y, z in combinations(range(1, 23), 2):
        for orientation in [1, -1]:
            for inside in [False, True]:
                seq = order[::orientation]
                r, t = sorted([seq.index(y), seq.index(z)])
                a, b = seq[r], seq[t]
                sites = seq[r+1:t] if inside else seq[t+1:]
                if len(sites) < (4 if inside else 3):
                    continue
                for _ in range(6):
                    G = nx.path_graph(order)
                    marks = set()
                    if inside:
                        v = rng.choice(sites)
                        side = [i for i in sites if i < v]
                        if len(side) < 3:
                            side = [i for i in sites if i > v]
                        if len(side) < 3:
                            continue
                        s = rng.randrange(r)
                        G.add_edges_from([(seq[s], "extra"), ("extra", v)])
                        i, j, k = sorted(rng.sample(side, 3), key=lambda x: abs(v-x))
                        f = 1 if i > v else -1
                        P = seq[:s+1]+["extra"]+list(range(v, i+f, f))
                        P += ["I", a, "J"]+list(range(j, k+f, f))+["K"]+seq[t:]
                        ends = a, a, b
                    else:
                        i, j, k = sorted(rng.sample(sites, 3), key=seq.index)
                        P = seq[:r+1]+["I"]+seq[seq.index(i):seq.index(j)+1]
                        P += ["J", b, "K"]+seq[seq.index(k):]
                        ends = a, b, b
                    for u, rname, endpoint in zip((i, j, k), "IJK", ends):
                        G.add_edges_from([(u, rname), (rname, endpoint)])
                        marks.add(frozenset([u, rname]))
                    assert (P[0], P[-1]) == (seq[0], seq[-1])
                    assert nx.is_simple_path(G, P)
                    assert marks <= set(map(frozenset, zip(P, P[1:])))
                    counts["middle reroutes" if inside else "outer reroutes"] += 1


def negative():
    for m in [4, 6, 10, 16]:
        G = nx.Graph()
        marks = set()
        for i in range(m):
            x, y, z = 3+3*i, 4+3*i, 5+3*i
            G.add_edges_from([(x, y), (x, z), (y, z), (0, x), (1, y), (2, z)])
            if i:
                marks.add(frozenset([x, y]))
        assert nx.node_connectivity(G) == 3
        assert nx.number_connected_components(G.subgraph(set(G)-{0, 1, 2})) == m
        assert len(set.union(*map(set, marks))) == 2*(m-1)
        G.remove_edge(3, 4)
        highest = 0
        for P in nx.all_simple_paths(G, 3, 4):
            cost = len(set(map(frozenset, zip(P, P[1:]))) & marks)
            highest = max(highest, cost)
            assert cost <= 2
            counts["cycles in hub control"] += 1
        assert highest == 2


def labels():
    names = range(6)
    choices = [frozenset(S) for l in (2, 3) for S in combinations(names, l)]
    for L in product(choices, repeat=3):
        if any(a != b and a//3 == b//3 for S, T in combinations(L, 2)
               for a, b in product(S, T)):
            continue
        assert L[0] == L[1] == L[2]
        assert len(L[0]) == 2
        counts["two shared names"] += 1
    z = 2020
    m = 10*z*(z-1)//2
    budget = z+m+375*(1010+m+2*(z+m)+2)
    assert budget < 10**11
    print("cover budget", budget)


def sharp():
    for m in [4, 5, 6, 8]:
        X, Y = 4*m, 4*m+1
        G = nx.cycle_graph(m)
        marks = set()
        for i in range(m):
            a = m+3*i
            b, c = a+1, a+2
            G.add_edges_from([(a, b), (b, c), (a, c), (a, i), (b, X), (c, Y)])
            if i:
                marks.add(frozenset([b, c]))
        assert nx.node_connectivity(G) == 3
        tree = G.copy()
        tree.remove_edge(0, m-1)
        for i in range(m):
            b, c = m+3*i+1, m+3*i+2
            tree.remove_edge(b, c)
            if i:
                tree.remove_edge(b, X)
                tree.remove_edge(c, Y)
        assert nx.is_tree(tree) and max(dict(tree.degree()).values()) <= 3
        G.remove_edge(m+1, m+2)
        assert max(nx.core_number(G).values()) <= 2
        highest = 0
        for P in nx.all_simple_paths(G, m+1, m+2):
            h = len(set(map(frozenset, zip(P, P[1:]))) & marks)
            highest = max(highest, h)
            assert h <= 3
            counts["cycles in sharp example"] += 1
        assert highest == 3


if __name__ == "__main__":
    weave()
    labels()
    negative()
    sharp()
    returns()
    for k, v in sorted(counts.items()):
        print(k, v)
    print("OK")
