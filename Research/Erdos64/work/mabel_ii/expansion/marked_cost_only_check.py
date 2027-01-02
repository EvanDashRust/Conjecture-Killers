"""Exercise each descent with actual paths; no cycle avoidance assumed."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
import random
import networkx as nx

rng = random.Random(64498)
counts = Counter()


def E(P):
    return set(frozenset(e) for e in zip(P, P[1:]))


def markcap(T, F):
    @lru_cache(None)
    def visit(x, used):
        return max([0]+[int(frozenset([x, y]) in F)+visit(y, used | (1 << y))
                        for y in T[x] if not used & (1 << y)])
    return max(visit(x, 1 << x) for x in T)


def core(Q, gates):
    V = set(gates)
    edges = set()
    for x, y in combinations(sorted(gates), 2):
        for p in nx.all_simple_paths(Q, x, y):
            V.update(p)
            edges.update(E(p))
    assert {frozenset(e) for e in Q.subgraph(V).edges} == edges
    return V, edges


def hit(H, C, F):
    C = set(C)
    forbidden = set()
    for x, y in combinations(sorted(C), 2):
        for p in nx.all_simple_paths(H, x, y):
            if len(set(p) & C) == 2 and E(p) & F:
                forbidden.add(frozenset(p))
    for size in range(len(H)+1):
        for X in combinations(sorted(H), size):
            if all(not g.isdisjoint(X) for g in forbidden):
                return set(X)


def verify(T, S0, F):
    h = markcap(T, F)
    j = 3+h*(2*h*(h*h+1)+3)
    high = 1
    coverage = set(S0)

    def family(S, cuts):
        nonlocal high
        buckets = defaultdict(dict)
        for W, gate, f in cuts:
            assert set(nx.node_boundary(T, W))-S == {gate}
            assert gate not in W | S
            assert f <= W | {gate}
            dest = []
            for z in sorted(set(nx.node_boundary(T, W)) & S):
                H = T.subgraph(W | {z, gate})
                if any(f in E(p) for p in nx.all_simple_paths(H, gate, z)):
                    dest.append(z)
            assert len(dest) >= 2
            buckets[tuple(dest[:2])][gate] = W
            counts["marked gates"] += 1
        for U in buckets.values():
            assert all(set(U).isdisjoint(w) for w in U.values())
            for A, B in combinations(U.values(), 2):
                assert A.isdisjoint(B) and not list(nx.edge_boundary(T, A, B))
            high = max(high, len(U))

    def recurse(S, H, saved):
        assert len(S) <= j and nx.is_connected(T.subgraph(H))
        assert set(nx.node_boundary(T, H)) <= S
        assert set(saved) & H == {saved[-1]} and nx.is_simple_path(T, saved)
        counts["component calls"] += 1
        present = {f for f in F if f <= H}
        if not present:
            return
        assert len(E(saved) & F) < h
        G = T.subgraph(H)
        tree = nx.Graph()
        for sites in nx.biconnected_components(G):
            center = frozenset(sites)
            tree.add_edges_from((center, v) for v in sites)
        first = []
        for D in (x for x in tree if isinstance(x, frozenset)):
            here = [f for f in present if f <= D]
            if not here:
                continue
            route = nx.shortest_path(tree, saved[-1], D)
            if any(isinstance(v, frozenset) and any(e <= v for e in present)
                   for v in route[:-1]):
                continue
            u = route[-2]
            W = set(nx.node_connected_component(G.subgraph(H-{u}), next(iter(D-{u}))))
            first.append((W, u, here[0], D))
        family(S, [(W, u, f) for W, u, f, _ in first])
        assert all(any(g <= W | {u} for W, u, _, _ in first) for g in present)
        for W, u, f, D in first:
            path = nx.shortest_path(G.subgraph(H-W), saved[-1], u)
            start = saved + path[1:]
            if len(D) == 2:
                C = [u, next(iter(D-{u}))]
                Z = {C[1]}
                counts["bridges"] += 1
            else:
                J = nx.Graph(G.subgraph(D))
                J.remove_edge(*f)
                raw = next(p for p in nx.all_simple_paths(J, *f) if u in p)
                C = raw[raw.index(u):]+raw[:raw.index(u)]
                Z = hit(G.subgraph(W | {u}), C, F)
                counts["cycle cuts"] += 1
            assert len(Z) <= 2*h*(h*h+1)
            S1 = S | Z | {u}
            coverage.update(S1)
            calls = []
            hang = []
            for Q in nx.connected_components(G.subgraph(W-S1)):
                Y = set(C) & Q
                if not Y:
                    calls.append((S1, Q))
                    continue
                B, used = core(G.subgraph(Q), Y)
                assert not used & F
                for U in nx.connected_components(G.subgraph(Q-B)):
                    gate, = set(nx.node_boundary(G.subgraph(Q), U))
                    targets = [e for e in F if e <= U | {gate}]
                    if targets:
                        hang.append((U, gate, targets[0]))
                        coverage.add(gate)
                        calls.append((S1 | {gate}, U))
                        counts["marked hung sides"] += 1
            family(S1, hang)
            for S2, U in calls:
                assert U.isdisjoint(C)
                connector = min((nx.shortest_path(G.subgraph(W), w, z)
                                 for w in C[1:] for z in U), key=len)
                i = C.index(connector[0])
                arc = C[:i+1]
                if f not in E(arc):
                    arc = [u]+C[:i-1:-1]
                assert f in E(arc)
                test = start+arc[1:]+connector[1:]
                assert len(E(test) & F) > len(E(saved) & F)
                if len(set(test[:-1])-S2) > 0:
                    counts["earlier uncharged sites"] += 1
                recurse(S2, set(U), test)

    for U in nx.connected_components(T.subgraph(set(T)-S0)):
        recurse(S0, set(U), [min(U)])
    assert all(not coverage.isdisjoint(f) for f in F)
    counts["verified covers"] += 1


def systems():
    base = [G for G in nx.graph_atlas_g() if len(G) >= 6 and
            min(dict(G.degree()).values()) >= 3 and nx.node_connectivity(G) >= 3]
    base += [nx.circular_ladder_graph(i) for i in range(5, 8)]
    base += [nx.random_regular_graph(3, 12, seed=s) for s in range(60)]
    for G in base:
        if nx.node_connectivity(G) < 3:
            continue
        for _ in range(3 if len(G) <= 7 else 8):
            F = set(map(frozenset, rng.sample(list(G.edges), rng.randint(1, len(G.edges)))))
            S = set(rng.sample(list(G), 3))
            verify(G, S, F)


def passage_pairs():
    for m in range(4, 19):
        # An actual two-name system with permitted extra exits.
        T = nx.path_graph(m)
        L = []
        for i in range(m):
            T.add_edges_from([(i, i+m), (i+m, -1), (i+m, -2), (i+m, -3)])
        for i in range(0, m-1, 2):
            L.append([-1, m+i, i, i+1, m+i+1, -2])
        for P, Q in combinations(L, 2):
            C = P + Q[-2:0:-1]
            assert nx.is_simple_path(T, C) and T.has_edge(C[-1], C[0])
            assert -3 not in C
            assert sum(i in C and i+m in C for i in range(m)) == 4
            counts["four independent passages"] += 1


if __name__ == "__main__":
    systems()
    passage_pairs()
    for key, n in sorted(counts.items()):
        print(key, n)
    print("OK")
