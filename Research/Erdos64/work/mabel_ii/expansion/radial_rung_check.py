"""Minimum-cycle geometry controls, including shared hubs and ordinary approaches."""
from collections import Counter
from itertools import combinations
import random
import networkx as nx

rng = random.Random(515)
counts = Counter()


def cyclic_paths(C):
    return [frozenset((u, v)) for u, v in zip(C, C[1:] + C[:1])]


def short_route(G, ends, C):
    a, b = ends
    H = G.copy()
    cyc = set(cyclic_paths(C))
    for u, v in H.edges():
        H[u][v]["weight"] = len(G) + 1 + (frozenset((u, v)) not in cyc)
    def cost(p):
        return sum(H[a][b]["weight"] for a, b in zip(p, p[1:]))
    return min((nx.shortest_path(H, x, y, weight="weight")
                for x in a for y in b), key=cost)


def control(G, C, P, Q, e, f, r):
    assert nx.shortest_path_length(G.subgraph(set(G)-set(Q)), P[0], P[-1]) == len(P)-1
    assert nx.shortest_path_length(G.subgraph(set(G)-set(P)), Q[0], Q[-1]) == len(Q)-1
    track = set(C)
    off = set(G) - track
    rungs = []
    for i, x in enumerate(P):
        for j, y in enumerate(Q):
            H = G.subgraph(off | {x, y})
            for path in nx.all_simple_paths(H, x, y, cutoff=r):
                rungs.append((i, j, path))
    assert any((i, j) == (0, 0) for i, j, _ in rungs)
    assert any((i, j) == (len(P)-1, len(Q)-1) for i, j, _ in rungs)
    for (a, c, p), (b, d, q) in combinations(rungs, 2):
        if a < b and c > d:
            lhs = b-a+c-d
            rhs = len(p)+len(q)-2
            if set(p[1:-1]) & set(q[1:-1]):
                assert max(b-a, c-d) <= rhs
                counts["intersecting inversions"] += 1
            else:
                assert lhs <= rhs
                counts["disjoint inversions"] += 1
    indices = sorted({a for a, b, q in rungs})
    last = -1
    for a, b in zip(indices, indices[1:]):
        if b-a <= 2*r:
            continue
        ap, c, p = max((record for record in rungs if record[0] <= a),
                       key=lambda row: (row[1], row[0]))
        bp, d, q = min((record for record in rungs if record[0] >= b),
                       key=lambda row: (row[1], row[0]))
        assert a-ap <= 2*r and bp-b <= 2*r
        assert c <= d and c >= last
        assert not any(c < j < d for i, j, _ in rungs)
        cycle = P[ap:bp+1] + q[1:-1] + Q[c:d+1][::-1] + p[-2:0:-1]
        assert len(cycle) >= 3 and len(cycle) == len(set(cycle))
        assert all(G.has_edge(x, y) for x, y in zip(cycle, cycle[1:] + cycle[:1]))
        last = d
        counts["bracketed true cycles"] += 1
        counts["shared opposite hub"] += c == d
    A = short_route(G, (e, f), C)
    visits = [j for j, x in enumerate(A) if x in track]
    forbidden = set(A)
    for i, j in zip(visits, visits[1:]):
        x, y = A[i], A[j]
        if (x in P) == (y in P):
            assert j == i+1 and frozenset((x, y)) in cyclic_paths(C)
        else:
            a = P.index(x if x in P else y)
            forbidden.update(P[max(0, a-r-(j-i)):a+r+(j-i)+1])
    for i, j, path in rungs:
        if P[i] not in forbidden:
            assert Q[j] in A
            counts["forced contacts on the connector"] += 1
    counts["ordinary distance tests"] += 1


def trials():
    for _ in range(380):
        n = rng.randrange(5, 14)
        G = nx.cycle_graph(n)
        for _ in range(rng.randrange(7)):
            G.add_edge(*rng.sample(range(n), 2))
        e, f = rng.sample(list(G.edges()), 2)
        a, b = e
        F = G.copy()
        F.remove_edge(*e)
        choices = [p for p in nx.all_simple_paths(F, a, b)
                   if frozenset(f) in cyclic_paths(p)]
        if not choices:
            continue
        chosen = min(choices, key=len)
        j = cyclic_paths(chosen).index(frozenset(f))
        P, Q = chosen[:j+1], chosen[j+1:][::-1]
        for r in (1, 2, 3):
            control(G, chosen, P, Q, e, f, r)
            control(G, chosen, Q, P, e, f, r)
    for n in range(6, 30):
        G = nx.path_graph(n)
        for i in range(0, n, 2):
            G.add_edge(n, i)
        G.add_edge(n, n-1)
        control(G, list(range(n+1)), list(range(n)), [n], (0,n), (n-1,n), 1)


if __name__ == "__main__":
    trials()
    for key in sorted(counts):
        print(key, counts[key])
    print("All checks passed")
