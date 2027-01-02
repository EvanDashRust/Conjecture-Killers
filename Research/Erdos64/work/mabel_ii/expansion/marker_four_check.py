"""Finite checks of four independent turns, order comparison and the two markers."""
from collections import Counter
from random import Random
from itertools import combinations
import networkx as nx

rng = Random(8903)
stats = Counter()


def violates(G):
    # Test all possible exceptions. Any acceptable subgraph remains after
    # peeling all other vertices of degree at most two.
    for q in sorted(G):
        V = set(G)
        while True:
            low = {v for v in V-{q} if len(set(G[v]) & V) < 3}
            if not low:
                break
            V -= low
        if len(V) > 1:
            return q, V
    return None


def brute(G):
    for s in range(2, len(G)+1):
        for W in combinations(sorted(G), s):
            if sum(len(set(G[v]) & set(W)) < 3 for v in W) < 2:
                return True
    return False


def sharp():
    for m in [4, 5, 6, 7, 8, 10, 25, 70]:
        x, y = 4*m, 4*m+1
        T = nx.cycle_graph(m)
        marked = set()
        for i in range(m):
            a, b, c = m+3*i, m+3*i+1, m+3*i+2
            T.add_edges_from([(a, b), (a, c), (b, c), (a, i), (x, b), (y, c)])
            marked.add(frozenset((b, c)))
        assert nx.node_connectivity(T) == 3
        G = T.copy()
        G.remove_edge(m+1, m+2)
        assert violates(G)
        G = T.copy()
        G.remove_edge(m-1, 0)
        assert not violates(G)
        stats["two marker choices"] += 1
        route = [0, m, m+2, m+1, x, m+4, m+5, m+3, 1, 2,
                 m+6, m+7, m+8, y, m+11, m+10, m+9]+list(range(3, m))
        assert nx.is_simple_path(G, route)
        assert len(marked & set(map(frozenset, zip(route, route[1:])))) == 4
        if m <= 8:
            best = 0
            for P in nx.all_simple_paths(G, 0, m-1):
                best = max(best, len(marked & set(map(frozenset, zip(P, P[1:])))))
                stats["ring marker routes"] += 1
            assert best == 4


def four_turns():
    # Chain starts a,b. The two spare gates in separate components can
    # be reached by turning early and by consuming the freed suffix.
    for i, j in combinations(range(0, 11), 2):
        for side in (0, 1):
            a, b, x, y = 0, 12, 21, 22
            G = nx.path_graph(11)
            G.add_edges_from([(i, 14), (j, 15), (b, 16)])
            gates = (14, 15, 10, 16)
            for v in gates:
                G.add_edges_from([(v, v+30), (v+30, x), (v+30, y)])
            if side:
                x, y = y, x
            route = list(range(i+1))+[14, 44, x, 45, 15]+list(range(j, 11))
            route += [40, y, 46, 16, 12]
            assert nx.is_simple_path(G, route) and route[0] == a and route[-1] == b
            edges = set(map(frozenset, zip(route, route[1:])))
            assert all(frozenset((v, v+30)) in edges for v in gates)
            stats["suffix splices"] += 1


def label_lists():
    for _ in range(2000):
        j = rng.randrange(4, 20)
        n = 5*j+21
        family = [set([0, 1]) | set(rng.sample(range(j), rng.randrange(1, 4)))
                  for _ in range(n)]
        # Extra rare names, from a tail of the original S list.
        for i in range(2, j):
            if i % 3 == 0:
                for U in family:
                    U.discard(i)
                for k in rng.sample(range(n), rng.randrange(1, 4)):
                    family[k].add(i)
        while True:
            c = Counter(v for U in family for v in U)
            rare = next((v for v in c if c[v] < 4), None)
            if rare is None:
                break
            family = [U for U in family if rare not in U]
        assert len(family) > 2*j+20 and min(c.values()) >= 4
        hit = rng.choice(family)
        assert all(c[v] - int(v in hit) >= 3 for v in c)
        stats["loss and pruning systems"] += 1


def trapped_graph(m, k):
    # marker m-1,0. Gate 1 and one left-end incidence at 0 to x.
    G = nx.cycle_graph(m)
    x, y = m+k, m+k+1
    G.add_edge(x, 0)
    for i in range(2, m):
        G.add_edge(y, i)
    G.add_edges_from(zip(range(m, m+k-1), range(m+1, m+k)))
    G.add_edges_from((x, i) for i in range(m, m+k))
    G.add_edge(1, m)
    G.add_edge(m+k-1, y)
    return G


def trapped():
    for m in range(6, 11):
        for k in range(4, 10):
            T = trapped_graph(m, k)
            assert nx.node_connectivity(T) == 3
            T.remove_edge(m-1, 0)
            assert not violates(T)
            rows = [(m+k, i) for i in range(m, m+k)]
            rows.extend((m+k+1, i) for i in range(2, m))
            M = set(map(frozenset, rows))
            best = max(len(M & set(map(frozenset, zip(Q, Q[1:]))))
                       for Q in nx.all_simple_paths(T, 0, m-1))
            assert best <= 3
            stats["trapped many-neighbor pairs"] += 1


def two_centers():
    graphs = [G for G in nx.graph_atlas_g() if len(G) >= 4]
    graphs += [nx.wheel_graph(i) for i in range(8, 11)]
    graphs += [nx.circular_ladder_graph(i) for i in range(4, 7)]
    # Cubic graphs and small graphs with high vertices.
    graphs += [nx.random_regular_graph(3, 10, seed=t) for t in range(14)]
    graphs += [trapped_graph(6, 4)]
    for T in graphs:
        if min(dict(T.degree()).values()) < 3 or nx.node_connectivity(T) < 3:
            continue
        for a, b in list(T.edges):
            if T.degree(a) != 3 or T.degree(b) != 3:
                continue
            G = nx.Graph(T)
            G.remove_edge(a, b)
            if violates(G):
                continue
            P = [set(map(frozenset, zip(Q, Q[1:])))
                 for Q in nx.all_simple_paths(G, a, b)]
            for x, y in combinations(sorted(set(T)-{a, b}), 2):
                A, B = set(G[x])-{y}, set(G[y])-{x}
                if min(len(A), len(B)) < 3:
                    continue
                J = nx.Graph(G.subgraph(set(G)-{x, y}))
                for X in combinations(sorted(A), 3):
                    for Y in combinations(sorted(B), 3):
                        marks = {frozenset((x, v)) for v in X} | {frozenset((y, v)) for v in Y}
                        if any(len(marks & q) >= 4 for q in P):
                            counts3 = "four available"
                        else:
                            counts3 = "separators"
                        stats[counts3] += 1
                        # By Menger, no loss of at most two sites disconnects
                        # the two terminal sets iff three disjoint paths exist.
                        if counts3 == "separators":
                            assert any(not any(C.intersection(X) and C.intersection(Y)
                                               for C in nx.connected_components(
                                                   J.subgraph(set(J)-set(D))))
                                       for D in combinations(sorted(J), 2))
                        elif set(X) == set(Y):
                            stats["three singleton paths"] += 1


if __name__ == "__main__":
    for T in nx.graph_atlas_g():
        if len(T) > 1:
            assert bool(violates(T)) == brute(T)
            stats["exact (H) tests"] += 1
    sharp()
    four_turns()
    two_centers()
    trapped()
    label_lists()
    for label, n in sorted(stats.items()):
        print(label, n)
    print("OK")
