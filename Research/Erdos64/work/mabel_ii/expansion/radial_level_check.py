"""Finite checks for occupied levels and localized parity after arbitrary deletion."""
from collections import Counter
import itertools
import random
from fractions import Fraction
import networkx as nx

rng = random.Random(857)
C = Counter()


def edges(path):
    return {frozenset(pair) for pair in zip(path, path[1:])}


def trial():
    n = rng.randrange(12, 42)
    G = nx.cycle_graph(n)
    for _ in range(rng.randrange(6)):
        G.add_edge(*rng.sample(range(n), 2))
    start = rng.randrange(n)
    size = rng.randrange(3, 1+n//3)
    A = set(range(start, start+size))
    A = {a % n for a in A}
    assert nx.is_connected(G.subgraph(A))
    f = nx.multi_source_dijkstra_path_length(G, A)
    d = rng.randint(1, max(f.values()))
    deleted = set(rng.sample(range(n), rng.randint(1, 6)))
    deleted.add((start + size//2) % n)
    all_sites = set(G)
    small = {a for a in G if f[a] <= d}
    W = G.subgraph(small - deleted)
    X = G.subgraph(all_sites - deleted)
    pair = next(((x, y) for x, y in itertools.combinations(A-deleted, 2)
                 if nx.has_path(X, x, y) and not nx.has_path(W, x, y)), None)
    if pair is None:
        return
    path = nx.shortest_path(X, *pair)
    index = {v: i for i, part in enumerate(nx.connected_components(W)) for v in part}
    levels = {f[v] for v in deleted if f[v] <= d}
    groups = [list(vals) for occupied, vals in
              itertools.groupby(range(d+1), lambda a: a not in levels) if occupied]
    assert sum(len(block)-1 for block in groups) >= d - 2*len(levels)
    C["lost connections"] += 1
    paid = set()
    for block in groups:
        if len(block) < 2:
            continue
        a, b = min(block), max(block)
        ball = {v for v in G if f[v] <= a}
        visits = [j for j, v in enumerate(path) if v in ball]
        i, j = next((i, j) for i, j in zip(visits, visits[1:])
                    if index[path[i]] != index[path[j]])
        assert j > i+1
        U = nx.node_connected_component(G.subgraph(all_sites-ball), path[i+1])
        labels = set(nx.node_boundary(G, U))
        assert all(f[v] == a and v not in deleted for v in labels)
        first = {x for x in labels if index[x] == index[path[i]]}
        marks = {frozenset((x, y)) for x in first for y in G[x] if y in U}
        exterior = nx.shortest_path(G.subgraph(ball), path[j], path[i])
        cycle = path[i:j] + exterior[:-1]
        assert len(set(cycle)) == len(cycle) and nx.is_simple_path(G, cycle)
        assert len(marks & edges(cycle+[cycle[0]])) % 2
        local = {frozenset((x,y)) for x,y in G.edges() if a <= min(f[x], f[y])
                 and max(f[x], f[y]) <= b}
        assert not paid & local
        paid.update(local)
        C["disjoint interval parities"] += 1
        for old in nx.cycle_basis(G):
            e = edges(old+[old[0]])
            if len(marks & e) % 2:
                assert len(e & local) >= b-a
                C["odd witness length checks"] += 1


def exponents():
    # The fixed point Q obeys Q^2 - 3 Q - 2 = 0.
    for k in range(3000, 4000):
        q = Fraction(k, 1000)
        following = 1 + 2*q*(q+1)/(3*q+2)
        assert (following > q) == (q*q - 3*q - 2 < 0)
        if q*q - 3*q - 2 < 0:
            assert 1/q > Fraction(2807, 10000)
            assert 1/(2*(q-1)) > Fraction(1951, 10000)
            assert 1/q < Fraction(1, 2)
        C["transfer exponent checks"] += 1


if __name__ == "__main__":
    exponents()
    for _ in range(1400):
        trial()
    for key in sorted(C):
        print(key, C[key])
    print("All checks passed")
