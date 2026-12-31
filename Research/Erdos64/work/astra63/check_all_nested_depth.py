"""Structural replay for all_nested_depth. Requires networkx, no cycle exclusions."""
from itertools import combinations, product
from random import Random
from collections import Counter
import networkx as nx

rng = Random(6825157)
stats = Counter()


def graph():
    G = nx.complete_graph(4)
    root = 0
    if rng.randrange(2):
        G.remove_edge(0, 1)
        G.add_edges_from([(0, 4), (4, 1)])
        root = 4
    for _ in range(rng.randint(2, 4)):
        x, y = rng.choice([(x, y) for x, y in G.edges() if max(G.degree(x), G.degree(y)) <= 3])
        G.remove_edge(x, y)
        for _ in range(rng.randint(1, 3)):
            n = len(G)
            R = nx.wheel_graph(rng.randint(4, 6))
            R.remove_edge(1, 2)
            G.add_edges_from((a+n, b+n) for a, b in R.edges())
            G.add_edge(x, n+1)
            x = n+2
        G.add_edge(x, y)
    assert nx.is_biconnected(G)
    return G, root


def cuts(G, root):
    res = []
    edges = list(G.edges())
    for e, f in combinations(edges, 2):
        G.remove_edge(*e)
        G.remove_edge(*f)
        A = frozenset(G)-nx.node_connected_component(G, root)
        if A:
            res.append((A, frozenset([e, f])))
        G.add_edge(*e)
        G.add_edge(*f)
    return sorted(res, key=lambda it: -len(it[0]))


def same(G, A, B):
    f = next(iter(A[1]))
    K = G.copy()
    K.remove_edge(*f)
    bridges = {frozenset(x) for x in nx.bridges(K)}
    return all(e == f or frozenset(e) in bridges for e in B[1])


def test(G, chain):
    stats['chains'] += 1
    V = [x[0] for x in chain]
    usage = Counter()
    i = 0
    while i < len(chain):
        j = i
        while j+1 < len(chain) and same(G, chain[j], chain[j+1]):
            j += 1
        if j > i:
            assert same(G, chain[i], chain[j])
            F = chain[i][1] | chain[j][1]
            outside = (V[i-1] if i else frozenset(G)) - V[i]
            inside = V[j] - (V[j+1] if j+1 < len(V) else set())
            middle = list(nx.connected_components(G.subgraph(V[i]-V[j])))
            assert len(middle) == len(F)-2
            stats['shared' if len(F) == 3 else 'four'] += 1
            if i > 0 and j+1 < len(V):
                stats['interior'] += 1
            choices = []
            for A in [outside, inside]+middle:
                usage.update(A)
                H = G.subgraph(A)
                assert nx.is_connected(H)
                assert sum(d < 3 for _, d in H.degree()) <= 4
                u, v = [x for e in F for x in e if x in A]
                P = nx.shortest_path(H, u, v)
                paths = [P]
                if u == v:
                    stats['coincident'] += 1
                else:
                    if len(P) > 1:
                        K = H.copy()
                        K.remove_edge(*rng.choice(list(zip(P, P[1:]))))
                        if nx.has_path(K, u, v):
                            paths.append(nx.shortest_path(K, u, v))
                choices.append(paths)
            for case in product(*choices):
                C = nx.Graph()
                C.add_edges_from(F)
                for P in case:
                    nx.add_path(C, P)
                assert nx.is_connected(C) and all(d == 2 for _, d in C.degree())
                assert len(C) == len(F)+sum(len(P)-1 for P in case)
                assert all(set(C) & (V[a]-V[a+1]) for a in range(i, j))
                stats['cycles'] += 1
        i = j+1
    assert max(usage.values(), default=0) <= 2
    stats['charged_twice'] += sum(x == 2 for x in usage.values())


for _ in range(36):
    G, root = graph()
    if max(dict(G.degree()).values()) > 3:
        stats['high'] += 1
    if G.degree(root) == 2:
        stats['defect'] += 1
    lists = cuts(G, root)
    stats['shores'] += len(lists)
    for _ in range(17):
        L = []
        options = lists
        while options:
            chosen = rng.choice(options[:min(3, len(options))])
            L.append(chosen)
            options = [b for b in options if b[0] < chosen[0]]
        test(G, L)
for k in sorted(stats):
    print(k, stats[k])
assert all(stats[k] for k in ('high','defect','shared','four','interior','charged_twice'))
