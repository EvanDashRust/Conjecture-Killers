"""Finite geometry for radial_packet_returns and radial_near_arms."""
from collections import Counter
from itertools import combinations, product

import networkx as nx

stats = Counter()


def pack(paths):
    best = {frozenset(): []}
    for p in paths:
        X = frozenset(p)
        for Y, old in list(best.items()):
            if X.isdisjoint(Y) and len(best.get(X | Y, [])) < 1 + len(old):
                best[X | Y] = old + [p]
    return max(best.values(), key=len)


def minimum_hit(sets, G):
    for k in range(len(G) + 1):
        for Q in combinations(G, k):
            if all(not X.isdisjoint(Q) for X in sets):
                return set(Q)


def spreaches(G, S, T):
    return pack([p for u, v in product(S, T) for p in nx.all_simple_paths(G, u, v)
                 if not (set(p[1:-1]) & (S | T))])


def returns(G, S):
    return [p for u, v in combinations(S, 2) for p in nx.all_simple_paths(G, u, v)
            if not set(p[1:-1]) & S]


def core(H, S, Q, T, approaches):
    G = H.subgraph(set(H) - Q)
    R = (S - Q).union(*(set(p) for p in returns(G, S - Q)))
    assert not R & T
    hang = {}
    for W in nx.connected_components(G.subgraph(set(G) - R)):
        joints = set(nx.node_boundary(G, W))
        assert len(joints) <= 1
        if joints:
            x, = joints
            assert set(nx.node_boundary(H, W)) - {x} <= Q
            assert set(nx.node_boundary(H, W)) & Q
            for f in W:
                hang[f] = x, W
    used = set()
    arms = []
    for p in approaches:
        if Q & set(p):
            continue
        f = p[-1]
        x, W = hang[f]
        i = p.index(x)
        assert set(p[:i+1]) <= R and set(p[i+1:]) <= W
        qpath = next(route for q in Q for route in nx.all_simple_paths(
            H.subgraph(W | {x, q}), x, q) if f in route)
        arm = p[:i] + qpath
        assert nx.is_simple_path(H, arm)
        assert arm[-1] in Q and arm[0] in S - Q
        assert set(arm[1:-1]).isdisjoint(S | Q)
        assert set(arm[:-1]).isdisjoint(used)
        used.update(arm[:-1])
        arms.append(arm)
        stats["physical fan arms"] += 1
    assert len(arms) >= len(approaches) - len(Q)
    for p, q in combinations(arms, 2):
        if p[-1] == q[-1]:
            assert nx.is_simple_path(H, p + q[-2::-1])
            if p[-1] in S:
                stats["on-cycle hub pairs"] += 1
            else:
                stats["off-cycle hub pairs"] += 1
    stats["core checks"] += 1
    return arms


def check_cuts(G):
    for cyc in nx.cycle_basis(G):
        S = set(cyc)
        X = set(G) - S
        for i in range(1, len(X) + 1):
            for labels in combinations(X, i):
                T = set(labels)
                hits = [p for p in returns(G, S) if T.intersection(p)]
                p = len(pack(hits))
                Q = minimum_hit([set(path) for path in hits], G)
                assert len(Q) <= 2 * p
                approaches = spreaches(G, S, T)
                core(G, S, Q, T, approaches)


def hub(n, on):
    H = nx.cycle_graph(n + 1)
    S = set(H)
    hubsite = n if on else n + 1
    T = set()
    P = []
    for u in range(n):
        f = 2 * n + 2 + u
        nx.add_path(H, [u, f, hubsite])
        T.add(f)
        P.append([u, f])
    assert nx.is_biconnected(H)
    A = core(H, S, {hubsite}, T, P)
    assert len(A) == n


def flow_check(G, S, D):
    n = len(G)
    src, dst = -1, -2
    def inside(v):
        return 2 * v
    def outside(v):
        return 2 * v + 1

    E = [(src, inside(v), 0) for v in S] + [(outside(v), dst, 0) for v in D]
    E += [(inside(v), outside(v), 1) for v in G]
    E += [(outside(v), inside(w), 0) for v in G for w in G[v]]
    N = nx.DiGraph()
    N.add_weighted_edges_from(E, weight="capacity")
    for a, b in N.edges():
        N[a][b]["capacity"] = N[a][b]["capacity"] or (n + 1)
    target = nx.maximum_flow_value(N, src, dst, capacity="capacity")

    paths = []
    for k in range(target + 1):
        occupied = set()
        for p in paths:
            route = [src] + [item for v in p for item in (inside(v), outside(v))] + [dst]
            occupied.update(zip(route, route[1:]))
        R = nx.DiGraph()
        R.add_nodes_from(N)
        R.add_weighted_edges_from((a, b, c) for a, b, c in E
                                  if c == 0 or (a, b) not in occupied)
        R.add_weighted_edges_from((b, a, 0) for a, b in occupied if b != dst)
        dist, traces = nx.single_source_dijkstra(R, src)
        for j in range(1, min(n + 1, dist.get(dst, n) + 1)):
            A = {v for v in G if dist.get(outside(v), n+2) <= j}
            B = {v for v in G if dist.get(outside(v), n+2) <= j + 1}
            assert len(S - A) <= k
            assert len(set(nx.node_boundary(G, A))) <= k + len(B - A)
            for p in paths:
                assert [v for v in p if v in A] == p[:len(A & set(p))]
            stats["residual frontier tests"] += 1
        if k == target:
            assert dst not in traces
            break
        route = traces[dst]
        F = nx.DiGraph()
        F.add_edges_from(occupied)
        for u, v in zip(route, route[1:]):
            if F.has_edge(v, u):
                F.remove_edge(v, u)
                stats["flow reversals"] += 1
            else:
                assert not F.has_edge(u, v)
                F.add_edge(u, v)
        nxt = []
        seen = set()
        for _ in range(k + 1):
            aug = nx.shortest_path(F, src, dst)
            F.remove_edges_from(zip(aug, aug[1:]))
            p = [v // 2 for v in aug if v >= 0 and v % 2 == 0]
            p = p[max(i for i, v in enumerate(p) if v in S):]
            p = p[:1 + min(i for i, v in enumerate(p) if v in D)]
            assert p[0] in S and p[-1] in D and not set(p).intersection(seen)
            assert len(p) == 1 or nx.is_simple_path(G, p)
            seen.update(p)
            nxt.append(p)
        assert len(seen) <= sum(map(len, paths)) + dist[dst]
        paths = nxt
        stats["flow augmentations"] += 1
    stats["networks"] += 1


def arc_switches(r):
    # A cycle of fixed rails alternating with 2r switchable 2/3-edge passages.
    G = nx.cycle_graph(4 * r)
    base = list(G)
    for i in range(2 * r):
        u, v = 2 * i, 2 * i + 1
        G.remove_edge(u, v)
        nx.add_path(G, [u, 4*r + i, v])
        nx.add_path(G, [u, 6*r + 2*i, 6*r + 2*i + 1, v])
    for a, b in combinations(base, 2):
        arcs = [base[a:b+1], base[b:] + base[:a+1]]
        def segments(p):
            return [tuple(sorted(e)) for e in zip(p, p[1:]) if min(e) % 2 == 0
                    and abs(e[0]-e[1]) == 1]
        p = max(arcs, key=lambda q: len(segments(q)))
        choices = segments(p)[:r]
        assert len(choices) == r
        costs = set()
        for bits in product((0, 1), repeat=r):
            trace = [p[0]]
            for u, v in zip(p, p[1:]):
                e = (u, v)
                if e in choices:
                    i = u // 2
                    trace.extend([6*r + 2*i, 6*r + 2*i + 1]
                                 if bits[choices.index(e)] else [4*r + i])
                elif min(e) % 2 == 0 and v == u + 1:
                    trace.append(4*r + u//2)
                trace.append(v)
            assert nx.is_simple_path(G, trace)
            costs.add(len(trace) - 1)
            stats["simultaneous lifted arcs"] += 1
        assert len(costs) == r + 1


if __name__ == "__main__":
    for G in nx.graph_atlas_g():
        if 3 <= len(G) <= 7 and nx.is_biconnected(G) and G.size() <= 10:
            check_cuts(G)
        if 4 <= len(G) <= 7 and nx.is_connected(G) and G.size() <= 10:
            for h in [2, 3]:
                flow_check(G, set(list(G)[:h]), set(list(G)[-h:]))
    for on in [False, True]:
        hub(14, on)
    for r in range(1, 6):
        arc_switches(r)
    print("Atlas through seven sites and ten edges, plus targeted synthetic fixtures")
    for name in sorted(stats):
        print(name, stats[name])
    print("All checks passed")
