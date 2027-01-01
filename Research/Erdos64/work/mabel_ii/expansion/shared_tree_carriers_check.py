"""Finite controls for shared_tree_carriers.md. Run with python -B."""
from collections import Counter
from random import Random
import networkx as nx


rng = Random(20270101)
totals = Counter()


def verify(labels, tests):
    J = nx.Graph()
    E = Q = 0
    owners = {}
    private_neighbors = []
    for i, (F, P, D) in enumerate(tests):
        assert P.isdisjoint(D)
        assert nx.is_connected(F.subgraph(P)) and len(P) >= 2
        assert set(nx.node_boundary(F, P)) <= D
        assert not list(F.subgraph(labels).edges())
        A = P | D
        J = nx.compose(J, F.subgraph(A))
        E += sum(F.degree(x) < 3 for x in set(F)-labels)
        Q += len(D)
        for x in A-labels:
            assert x not in owners
            owners[x] = i
        for x in P:
            assert set(F[x]) <= A
        for y in P & labels:
            if F.degree(y) <= 2:
                v = min(P.intersection(F[y]))
                assert v not in labels
                private_neighbors.append((i, y, v))
    Z = set(J).intersection(labels)
    assert sum(J.degree(x) < 3 for x in J) <= len(Z) + Q + E
    incidences = set()
    location = {}
    for k, C in enumerate(nx.connected_components(J.subgraph(set(J)-Z))):
        assert len({owners[x] for x in C}) == 1
        for x in C:
            location[x] = k
        incidences.update((k, y) for y in nx.node_boundary(J, C))
    selected = set()
    for i, y, v in private_neighbors:
        p = (location[v], y)
        assert owners[v] == i and p in incidences and p not in selected
        selected.add(p)
    totals['unions'] += 1
    totals['labels_used'] += len(Z)
    totals['low_occurrence_pairs'] += len(selected)
    totals['total_incidence_pairs'] += len(incidences)


for trial in range(250):
    # Only the union interfaces are under test. Dyadic exclusion is not
    # required here or inferred for these fixtures.
    h = rng.randint(4, 15)
    labels = set(range(h))
    tests = []
    for i in range(rng.randint(2, 12)):
        n = rng.randint(3, 20)
        U = list(range(100 + 100*i, 100 + 100*i + n))
        F = nx.cycle_graph(U)
        for y in rng.sample(sorted(labels), rng.randint(2, h)):
            for x in rng.sample(U, rng.randint(2, min(n, 4))):
                F.add_edge(y, x)
        D = set(rng.sample(sorted(F), rng.randint(0, min(5, n-2))))
        P = max(nx.connected_components(F.subgraph(set(F)-D)), key=len)
        if len(P) < 2:
            D = set()
            P = set(F)
        tests.append((F, P, D))
    verify(labels, tests)
assert totals['low_occurrence_pairs'] > totals['labels_used']
for k in sorted(totals):
    print(k, totals[k])
