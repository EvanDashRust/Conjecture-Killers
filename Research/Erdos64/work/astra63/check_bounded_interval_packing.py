"""Finite checks for bounded_interval_packing.md. No order comparison is assumed.

Python 3.12 with NetworkX 3.7. Keep assertions enabled.
"""
import itertools as it
import random
import networkx as nx


def edges(q):
    return frozenset(tuple(sorted(e)) for e in zip(q, q[1:] + q[:1]))


def classes(G, cycles, L, K):
    assert K > 4 * L and all(len(q) < L or len(q) > K for q in cycles)
    pairs = {tuple(sorted(e)): {tuple(sorted(e))} for e in G.edges}
    short = [edges(q) for q in cycles if len(q) < L]
    for Q in short:
        for e in Q:
            pairs[e].update(Q)
    # Actual pairwise relation tested before taking any transitive closure.
    for e, others in pairs.items():
        assert all(pairs[f] == others for f in others)
    parts = sorted({frozenset(p) for p in pairs.values()}, key=sorted)
    sets = [{v for e in B for v in e} for B in parts]
    assert all(len(a & b) <= 1 for a, b in it.combinations(sets, 2))
    assert sum(map(len, parts)) == G.number_of_edges()
    for B in parts:
        if len(B) > 1:
            F = G.edge_subgraph(B)
            assert nx.is_biconnected(F) and nx.diameter(F) < L
        assert all(len(q) < L or not edges(q) <= B for q in cycles)
    I = nx.Graph()
    for i, V in enumerate(sets):
        I.add_edges_from((~i, v) for v in V)
    I.remove_nodes_from([v for v in G if I.has_node(v) and I.degree(v) < 2])
    assert nx.girth(I) * L > 2 * K
    return parts, sets, I


def atlas():
    count = 0
    for G in nx.graph_atlas_g():
        if not len(G) or not nx.is_connected(G):
            continue
        cycles = list(nx.simple_cycles(G))
        L = max([3] + list(map(len, cycles))) + 1
        _, _, I = classes(G, cycles, L, 4 * L + 1)
        assert nx.is_forest(I) if I else not G.edges
        count += 1
    print("connected atlas graphs", count)


def necklaces():
    # Large cycles through overlapping short pieces with a third contact.
    r = random.Random(631)
    ncases = lifts = 0
    for trial in range(50):
        G = nx.cycle_graph(47)
        candidates = []
        for i in (0, 7, 14, 21, 28, 35):
            j = (i + 1) % 47
            v = len(G)
            d = r.randrange(1, 4)
            nx.add_path(G, [i] + list(range(v, v+d)) + [j])
            u = len(G)
            nx.add_path(G, [v, u, u+1, u+2, u])
            for t in range(r.randrange(5)):
                G.add_edge(u+1, len(G))
            candidates.append((i, j))
        cycles = list(nx.simple_cycles(G))
        P, S, I = classes(G, cycles, 6, 26)
        pick = []
        for i, j in candidates:
            k = next(k for k, B in enumerate(P) if (i, j) in B)
            assert {i, j} <= set(I[~k])
            pick.append((k, i, j))
        assert min(nx.shortest_path_length(I, ~a[0], ~b[0])
                   for a, b in it.combinations(pick, 2)) >= 12
        residual = G.copy()
        rem = set()
        removed = set()
        menus = []
        for k, i, j in pick:
            menus.append(list(nx.all_simple_paths(G.edge_subgraph(P[k]), i, j)))
            residual.remove_edges_from(P[k])
            rem.update(S[k] - {i, j})
            removed.add(~k)
        residual.remove_nodes_from(rem)
        removed.update(rem.intersection(I))
        T = I.copy()
        T.remove_nodes_from(removed)
        def cost(H):
            return sum(max(0, 2-d) for _, d in H.degree())
        assert cost(T) <= cost(I) + sum(I.degree(v) for v in removed)
        for C in nx.connected_components(T):
            ports = {v for v in C if v >= 0}
            if ports:
                assert ports <= nx.node_connected_component(residual, min(ports))
        for selected in it.product(*menus):
            q = []
            for path, nxt in zip(selected, selected[1:] + selected[:1]):
                q.extend(path[:-1])
                q.extend(nx.shortest_path(residual, path[-1], nxt[0])[:-1])
            assert len(set(q)) == len(q) > 26
            assert edges(q) == edges(list(range(47))) or any(
                edges(q) == edges(Q) for Q in cycles)
            lifts += 1
        ncases += 1
    print("necklaces", ncases, "physical lifts", lifts)


def cuts():
    # The parity cut in arbitrary labeled trees across a balanced subdivision.
    r = random.Random(632)
    total = 0
    for _ in range(50):
        labels = [r.randrange(2) for _ in range(7)]
        depths = {(i, j): r.randrange(50) for i in range(7)
                  for j in range(7) if i != j}
        G = nx.Graph()
        for i, j in it.combinations(range(7), 2):
            p = r.randrange(1, 100)
            if (p + depths[i, j] + depths[j, i]) % 2 == labels[i] ^ labels[j]:
                G.add_edge(i, j, cost=p)
        for Q in nx.simple_cycles(G):
            a = sum(G[u][v]['cost'] + depths[u, v] + depths[v, u]
                    for u, v in edges(Q))
            assert a % 2 == 0
            total += 1
    print("parity-selected cycles", total)


if __name__ == '__main__':
    assert __debug__
    atlas()
    necklaces()
    cuts()
