"""Check the repeated-label accounting and the subtree hitting procedure."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


rng = Random(11307092)
tests = Counter()


def ispower(n):
    return n >= 2 and n & (n-1) == 0


def dyadic_free(G):
    return not any(ispower(len(C)) for C in nx.simple_cycles(G))


def exercise(G, T, bags, H):
    assert nx.is_tree(T)
    for x in G:
        sub = [i for i in T if x in bags[i]]
        assert sub and nx.is_connected(T.subgraph(sub))
    assert all(any({x, y} <= b for b in bags.values()) for x, y in G.edges)
    paths = []
    for x, y in combinations(sorted(H), 2):
        for line in nx.all_simple_paths(G, x, y):
            A = set(line[1:-1])
            if ispower(len(line) - 1) and A.isdisjoint(H):
                paths.append((line, A, {i for i in T if bags[i] & A}))
    levels = nx.single_source_shortest_path_length(T, next(iter(T)))
    tops = [min(R, key=lambda i: levels[i]) for _, _, R in paths]
    active = list(range(len(tops)))
    occupied, hits, used = set(), set(), set()
    proj = Counter()
    while active:
        k = max(active, key=lambda i: levels[tops[i]])
        line, A, R = paths[k]
        assert R.isdisjoint(occupied)
        assert A.isdisjoint(used)
        occupied.update(R)
        used.update(A)
        hits.add(tops[k])
        active = [j for j in active if tops[k] not in paths[j][2]]
        proj[len(line)-1] += 1
        tests["chosen"] += 1
    assert all(v <= 2 * len(H) for v in proj.values())
    S = set().union(*(bags[i] for i in hits)) - H
    assert all(A & S for _, A, _ in paths)
    p = 2.25
    K = sum(len(b)**p for b in bags.values())
    assert len(S)**p <= K * len(hits)**(p-1) + 1e-6
    apex = -1
    F = G.subgraph(set(G)-H-S).copy()
    for x in list(F):
        seen = H.intersection(G[x])
        assert len(seen) <= 1
        if seen:
            F.add_edge(x, apex)
    assert dyadic_free(F)
    tests["folds"] += 1
    tests["powers"] += len(paths)


for G in nx.graph_atlas_g():
    if len(G) < 2 or not nx.is_connected(G) or not dyadic_free(G):
        continue
    _, tree = nx.approximation.treewidth_min_fill_in(G)
    bags = {i: set(i) for i in tree}
    for _ in range(15):
        H = set(rng.sample(list(G), rng.randint(1, len(G))))
        exercise(G, tree, bags, H)


def repeated(t, h):
    # Every original edge has three steps, so only non-dyadic cycles occur.
    A = set(range(h))
    G, T, B = nx.Graph(), nx.Graph(), {0: set(A)}
    T.add_node(0)
    G.add_nodes_from(A)
    sides = []
    for _ in range(t):
        U = set()
        for _ in range(2):
            z = len(G)
            G.add_node(z)
            U.add(z)
            j = len(B)
            B[j] = A | {z}
            T.add_edge(0, j)
            for y in sorted(A):
                a, b = len(G), len(G) + 1
                nx.add_path(G, [z, a, b, y])
                U.update([a, b])
                B[len(B)] = {z, a, b, y}
                T.add_edge(j, len(B)-1)
        assert set(nx.node_boundary(G, U)) == A
        assert all(len(U.intersection(G[x])) == 2 for x in A)
        assert any(True for _ in nx.cycle_basis(G.subgraph(U | A)))
        sides.append(U)
    assert nx.is_tree(T)
    assert all(nx.is_connected(T.subgraph([j for j in B if x in B[j]])) for x in G)
    # The actual bound h=3 follows from one cycle. A longer list need only
    # witness the counting inequality for this decomposition.
    Y = set().union(*(b for b in B.values() if len(b) >= h))
    for D in range(1, t + 2):
        high = {y for y in A if t > D}
        assert all(G.degree(y) > 2 * D for y in high)
        K = sum(len(b)**2.25 for b in B.values())
        assert len(Y) <= K * h**(-1.25) + 1e-6
        assert t * len(A-high) <= (D+1)*len(Y)
        assert sum(G.degree(y) for y in high) >= 2*t*h-2*(D+1)*len(Y)
        tests['repeated'] += 1


for t in range(2, 12):
    for h in range(3, 9):
        repeated(t, h)
for key in sorted(tests):
    print(key, tests[key])
