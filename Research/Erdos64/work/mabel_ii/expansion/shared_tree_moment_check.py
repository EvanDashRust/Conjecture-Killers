"""Finite controls for shared_tree_moment.md. Run with python -B."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import ceil
from random import Random
import networkx as nx


rng = Random(1072601)
p0, a0 = F(9, 4), F(5, 8)
rho0 = 1 - p0 * (1 - a0)
eps0, eta0 = F(1, 32), F(1, 2)
assert 0 < eps0 * p0 < min(rho0, eta0) / 2
assert rho0 == F(5, 32)
for C_power in [0, 1, 7, 1000]:
    log_A = 2 * p0 - 1 + p0 * C_power
    j = ceil((1 + log_A) / (min(rho0, eta0) - eps0 * p0))
    log_Q = log_A + j * eps0 * p0
    assert log_Q <= min(rho0 * j - 1, j * eta0)
    assert 2 * p0 - 1 > 1
p, a, eps, rho = map(float, [p0, a0, eps0, rho0])
counts = defaultdict(int)


def at_most(a, b):
    assert a <= b + 1e-6 * (b + 1), (a, b)


def build(G, M, R):
    n = len(G)
    J = 0
    while 2 * R**J < n:
        J += 1
    s = [2 * R ** (J - j) for j in range(J + 1)]
    T, B = nx.Graph(), {}
    E = [0.0] * (J + 1)
    cost = [0.0] * (J + 1)
    budget = [0.0] * J
    c, seen = [1.0], [set() for _ in s]

    def add(bag, parent):
        k = len(B)
        B[k] = set(bag)
        T.add_node(k)
        if parent is not None:
            T.add_edge(parent, k)
        return k

    def visit(V, marked, j, parent):
        m, h = len(V), len(marked)
        private = V - marked
        assert m <= s[j] and (private or not j or V == set(G))
        assert private.isdisjoint(seen[j])
        seen[j].update(private)
        assert set(nx.node_boundary(G, private)) <= marked
        E[j] += h**p
        if j == J:
            cost[j] += m**p
            add(V, parent)
            return
        t = s[j + 1]
        if m <= t:
            budget[j] += h**p
            counts['carried'] += 1
            visit(V, marked, j + 1, parent)
            return

        # Synthetic splits only. Add sites until each closure fits.
        Y = set(marked)
        while True:
            children = [(W, set(nx.node_boundary(G, W)))
                        for W in nx.connected_components(G.subgraph(V - Y))]
            big = [W for W, A in children if len(W) + len(A) > t]
            if not big:
                break
            W = big[0]
            if rng.randrange(2):
                Y.add(max(sorted(W), key=G.degree))
            else:
                Y.add(rng.choice(sorted(W)))
        D = len(Y) + sum(len(A) for _, A in children)
        c[0] = max(c[0], D / (m * t**(-a) + h * (m / t)**eps))
        root = add(Y, parent)
        cost[j] += len(Y)**p
        budget[j] += D**p
        for W, A in children:
            counts['exterior'] += len(A)
            assert A <= Y
            visit(W | A, A, j + 1, root)

    visit(set(G), set(M), 0, None)
    A = 2**(2 * p - 1) * c[0]**p
    for j in range(J):
        at_most(cost[j] + E[j + 1], budget[j])
        at_most(budget[j], A * (R**(p - 1) * n * s[j + 1]**(-rho)
                               + R**(eps * p) * E[j]))
        counts['steps'] += 1
    at_most(cost[-1], 2**p * n)
    at_most(sum(len(b)**p for b in B.values()), sum(cost))
    return T, B


def exercise(G, R):
    n = len(G)
    M = {x for x in G if rng.randrange(12) == 0}
    T, B = build(G, M, R)
    counts['graphs'] += 1
    assert nx.is_tree(T)
    for v in G:
        nodes = [i for i in T if v in B[i]]
        assert nodes and nx.is_connected(T.subgraph(nodes))
    for x, y in G.edges:
        assert any({x, y} <= b for b in B.values())
    pair = defaultdict(float)
    for b in B.values():
        for x, y in combinations(sorted(b), 2):
            pair[x, y] += len(b)**(p - 2)
    paid = sum(len(b)**p for b in B.values())
    at_most(sum(pair.values()), paid / 2)
    for _ in range(20):
        Fset = set(rng.sample(sorted(G), rng.randrange(1, n + 1)))
        contacts = {x for x in Fset if rng.randrange(3) == 0}
        k = max(len(b & Fset) for b in B.values())
        if k < 2:
            continue
        counts['width_prices'] += 1
        at_most(k**p / 4, sum(pair[e] for e in combinations(sorted(Fset), 2)))
        r = max(0, k - len(contacts))
        at_most(r * k**(p - 1) / 4,
                sum(pair[x, y] for x, y in combinations(sorted(Fset), 2)
                    if x not in contacts or y not in contacts))
    prev = set(G)
    for H in range(2, max(map(len, B.values())) + 2):
        high = {i for i in T if len(B[i]) >= H}
        Y = set().union(*(B[i] for i in high))
        assert Y <= prev
        prev = Y
        at_most(len(Y) * H**(p - 1), paid)
        groups = defaultdict(set)
        charge = 0
        heavy_count = sum(len(B[i]) for i in high)
        for X in nx.connected_components(T.subgraph(set(T) - high)):
            adj = set(nx.node_boundary(T, X))
            assert adj <= high
            pooled = set().union(*(B[i] for i in X)) - Y
            if len(adj) == 1:
                key = ('solo', min(adj))
            else:
                key = ('many', min(X))
                charge += len(adj)
            groups[key].update(pooled)
        assert charge <= 2 * max(0, len(high) - 1)
        seen = set(Y)
        bill = 0
        for X in groups.values():
            assert seen.isdisjoint(X)
            seen.update(X)
            outside = set(nx.node_boundary(G, X))
            assert outside <= Y
            bill += len(outside)
        assert seen == set(G) and bill <= 3 * heavy_count
        counts['deletions'] += 1


for m in range(2, 45):
    exercise(nx.star_graph(m), 2)
    exercise(nx.complete_bipartite_graph(2, m), 3)
    exercise(nx.path_graph(m), 2)
    exercise(nx.gnp_random_graph(m, min(1, 3 / m), seed=rng.randrange(10**8)), 2)
for k in range(3, 10):
    exercise(nx.convert_node_labels_to_integers(nx.grid_2d_graph(k, k)), 2)
exercise(nx.empty_graph(120), 2)
exercise(nx.balanced_tree(3, 4), 2)
assert all(counts[x] for x in ['carried', 'exterior', 'width_prices', 'deletions'])
print("exact coefficient inequalities for four test constants")
for k, v in sorted(counts.items()):
    print(k, v)
