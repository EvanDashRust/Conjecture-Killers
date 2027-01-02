"""Combinatorial controls for the macroscopic gap and hub arguments."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random
import networkx as nx


rng = Random(642271)
count = Counter()


def arm(G, end1, end2, price):
    P = [end1] + [(end1, end2, i) for i in range(1, price)] + [end2]
    nx.add_path(G, P)
    return P


def append(P, Q):
    assert P[-1] == Q[0]
    P.extend(Q[1:])


def four(n, sites):
    a, b, c, d, e, f, g, h = sites
    G = nx.path_graph(n)
    P = list(range(a+1))
    offered = [rng.randint(1, 7) for _ in range(4)]
    A = arm(G, a, f, offered[0])
    B = arm(G, b, e, offered[1])
    C = arm(G, c, h, offered[2])
    D = arm(G, d, g, offered[3])
    for part in [A, list(range(f, g+1)), D[::-1], list(range(d, e+1)),
                 B[::-1], list(range(b, c+1)), C, list(range(h, n))]:
        append(P, part)
    saving = b-a+d-c+f-e+h-g-sum(offered)
    assert nx.is_simple_path(G, P) and n-len(P) == saving
    G.add_edge(0, n-1)
    assert G.has_edge(P[-1], P[0])
    count["four-ear paths and closures"] += 1


def rigid_test(G, s, t):
    I = set(G)-{s, t}
    if G.has_edge(s, t) or not nx.is_connected(G.subgraph(I)):
        return
    options = []
    for r in range(1, len(I)):
        for seq in combinations(I, r):
            W = set(seq)
            if len(set(nx.node_boundary(G, W))) <= 2:
                options.append(W)
    maximal = [W for W in options if not any(W < V for V in options)]
    interior = set().union(*maximal)
    retained = set(G)-interior
    R = G.subgraph(retained).copy()
    menu = {frozenset(e): {1} for e in R.edges}
    old = set()
    for i, W in enumerate(maximal):
        assert W.isdisjoint(old)
        old.update(W)
        a, b = sorted(nx.node_boundary(G, W))
        assert {a, b} <= retained and {a, b} != {s, t}
        assert all(frozenset((a, b)) != frozenset(nx.node_boundary(G, V))
                   for V in maximal[:i])
        K = G.subgraph(W | {a, b}).copy()
        paths = list(nx.all_simple_paths(K, a, b))
        assert set().union(*(set(P) for P in paths)) == set(K)
        menu[frozenset((a, b))] = {len(P)-1 for P in paths}
        K.add_edge(a, b)
        assert nx.is_biconnected(K)
        R.add_edge(a, b)
        count["rigid slots"] += 1
    assert nx.is_biconnected(R) and not R.has_edge(s, t)
    actual = {len(P)-1 for P in nx.all_simple_paths(G, s, t)}
    lifted = set()
    for P in nx.all_simple_paths(R, s, t):
        choices = [menu[frozenset(e)] for e in zip(P, P[1:])]
        lifted.update(map(sum, product(*choices)))
    assert lifted == actual
    R.add_edge(s, t)
    assert len(R) >= 4
    for a, b in combinations(sorted(R), 2):
        assert nx.is_connected(R.subgraph(set(R)-{a, b}))
        count["two site tests"] += 1
    count["rigid openings"] += 1


def nested_order(m, q):
    G = nx.path_graph(m*q)
    legs = defaultdict(list)
    # q sites per bin. Give a collection of contacts to each selected
    # pair, then order the right contacts in reverse.
    remaining = [list(range(i*q, (i+1)*q)) for i in range(m)]
    for row in remaining:
        rng.shuffle(row)
    pairs = list(combinations(range(m), 2))
    rng.shuffle(pairs)
    for i, j in pairs:
        k = rng.randint(0, min(5, len(remaining[i]), len(remaining[j])))
        if not k:
            continue
        x = sorted(remaining[i][:k])
        y = sorted(remaining[j][:k], reverse=True)
        del remaining[i][:k], remaining[j][:k]
        for a, b in zip(x, y):
            legs[i+j].append(arm(G, a, b, rng.randint(2, 8)))
    for L in legs.values():
        L.sort(key=lambda P: P[0])
        assert all(A[0] < B[0] < B[-1] < A[-1] for A, B in zip(L, L[1:]))
        P = list(L[0])
        for i, Q in enumerate(L[1:], 1):
            if i % 2:
                Q = Q[::-1]
            sign = 1 if Q[0] > P[-1] else -1
            append(P, list(range(P[-1], Q[0]+sign, sign)))
            append(P, Q)
        assert nx.is_simple_path(G, P)
        assert len(P)-1 >= sum(len(Q)-1 for Q in L)
        count["index sum zigzags"] += 1


def near_rail():
    n = 35
    # Test the geometry of moving a common contact to a label pool.
    # Outside the cut, an exact piece has only one rail contact left.
    G = nx.path_graph(n)
    spare = 1
    roots = [7, 11, 13, 16, 23]
    for v in roots:
        arm(G, v, spare, v-spare)
    rail = set(range(n))
    P = list(range(7, 24))
    G.remove_nodes_from(rail - set(P) - {spare})
    for x in P:
        for path in nx.all_simple_paths(G, x, spare):
            base = next(v for v in reversed(path[:-1]) if v in rail)
            assert base in roots
            delay = len(path)-1 - abs(base - spare)
            assert 0 <= delay <= (len(P)+2)**2
            count["restored temporary exits"] += 1


for n in range(8, 15):
    for chosen in combinations(range(n), 8):
        four(n, chosen)
for G in nx.graph_atlas_g():
    if len(G) < 4 or not nx.is_biconnected(G):
        continue
    for u, v in nx.non_edges(G):
        rigid_test(G, u, v)
for _ in range(50):
    nested_order(rng.randint(4, 18), rng.randint(5, 24))
near_rail()
for k in sorted(count):
    print(k, count[k])
