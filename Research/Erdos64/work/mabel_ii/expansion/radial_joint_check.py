"""Reproducible controls for the joint cuts, forest tails and projected rank."""
from collections import Counter, deque
from itertools import combinations
import random
import networkx as nx

rng = random.Random(842070)
checks = Counter()


def source_forest(G, roots):
    parent = {v: None for v in roots}
    depth = {v: 0 for v in roots}
    queue = deque(sorted(roots))
    while queue:
        v = queue.popleft()
        for u in G[v]:
            if u not in depth:
                depth[u] = depth[v] + 1
                parent[u] = v
                queue.append(u)
    return parent, depth


def ancestor_path(parent, a):
    path = [a]
    while parent[a] is not None:
        a = parent[a]
        path.append(a)
    return path


def source_and_attachment_groups():
    for _ in range(500):
        n = rng.randrange(10, 48)
        U = set(range(n))
        m = rng.randrange(2, 10)
        L = set(range(n, n + m))
        B = set(range(n + m, n + m + rng.randrange(1, 5)))
        F = nx.path_graph(n)
        for _ in range(6):
            F.add_edge(*rng.sample(range(n), 2))
        for u in B | L:
            for v in rng.sample(range(n), rng.randrange(1, 4)):
                F.add_edge(u, v)
        restored = nx.multi_source_dijkstra_path_length(F, B)
        A = {u for u in L if restored[u] >= 3}
        if not A:
            continue
        Y = B | (L - A)
        P, d = source_forest(F.subgraph(U | Y), Y)
        feet = {x: min(F[x], key=lambda u: d[u]) for x in A}
        q = min(2, min(d[u] for u in feet.values()))
        K = set()
        paths = {}
        for x, u in feet.items():
            p = ancestor_path(P, u)
            paths[x] = p
            assert p[-1] in Y
            assert nx.is_simple_path(F, [x] + p)
            for v in p:
                if d[v] >= q:
                    K.add(v)
                    assert min(nx.shortest_path_length(F.subgraph(U | {y}), v, y)
                               for y in Y) >= q
                    checks["nearest-root prefix sites"] += 1
        rails = nx.Graph()
        rails.add_nodes_from(K)
        for v in K:
            choices = [u for u in F[v] if u in K and P[u] == v]
            if choices:
                rails.add_edge(v, rng.choice(choices))
        covered = set()
        for verts in nx.connected_components(rails):
            first = max(verts, key=lambda a: d[a])
            assert first in feet.values()
            rail = ancestor_path(P, first)[:len(verts)]
            assert set(rail) == verts and not covered & verts
            covered.update(verts)
            checks["disjoint rails"] += 1
        assert covered == K
        # Use an actual vertex cut between the prefixes and B neighbors.
        G = F.subgraph(U).copy()
        G.add_edges_from((-1, v) for v in K)
        G.add_edges_from((-2, v) for v in nx.node_boundary(F, B))
        cut = nx.minimum_node_cut(G, -1, -2)
        assert set(cut) <= U
        W = set(cut)
        for C in nx.connected_components(F.subgraph(U - cut)):
            if not C.isdisjoint(K):
                W.update(C)
                assert set(nx.node_boundary(F, C)) <= cut | L
        assert K <= W
        comp = {u: min(C) for C in nx.connected_components(F.subgraph(W)) for u in C}
        image = {u: comp.get(u, u) for u in U | Y}
        contracted = nx.Graph()
        contracted.add_nodes_from(image.values())
        for u, v in F.subgraph(U | Y).edges():
            if image[u] != image[v]:
                contracted.add_edge(image[u], image[v])
        par, depth = source_forest(contracted, Y)
        branches = {}
        for x in A:
            p = ancestor_path(par, image[feet[x]])
            assert len(p) >= 2 and p[-1] in Y
            assert depth[p[0]] <= q
            branches.setdefault((p[-1], p[-2]), []).append(x)
        used = set()
        tree = nx.Graph()
        tree.add_edges_from((v, a) for v, a in par.items() if a is not None)
        for (y, child), labels in branches.items():
            support = set()
            for x, t in combinations(labels + [y], 2):
                r = image[feet[x]]
                b = image[feet[t]] if t != y else child
                walk = nx.shortest_path(tree, r, b)
                assert not set(walk) & Y
                assert len(walk) <= 2 * q + 1
                selected = {u for u in U if image[u] in walk}
                assert nx.is_connected(F.subgraph(selected))
                assert F[x].keys() & selected and F[t].keys() & selected
                assert len(selected - W) <= 2 * q + 1
                for a in (selected & W) - cut:
                    assert set(F[a]) <= selected | L
                support.update(selected)
                checks["individual attachment requests"] += 1
            assert not (support & used)
            used.update(support)
            checks["contracted attachment groups"] += 1


def turns():
    for _ in range(500):
        s = -1
        t = -2
        h = rng.randrange(2, 10)
        n = 20
        G = nx.Graph()
        G.add_edge(s, t)
        rails = []
        for i in range(h):
            p = list(range(n*i, n*(i+1)))
            nx.add_path(G, [s, *p, t])
            rails.append(p)
        at = [rng.sample(r, 2) for r in rails]
        j = h * n
        selected = []
        for i in range(h - 1):
            m = rng.randrange(2, n)
            route = [at[i][1], *range(j, j + m), at[i+1][0]]
            selected.append(route)
            nx.add_path(G, route)
            j += m
        meeting = nx.Graph(G)
        meeting.remove_node(t)
        blocks = list(nx.biconnected_components(meeting))
        assert any(all(set(path) <= C for path in selected) for C in blocks)
        seq = []
        for i, path in enumerate(selected):
            if i:
                a, b = at[i]
                sign = 1 if a < b else -1
                seq += list(range(a + sign, b, sign))
            seq += path
        assert nx.is_simple_path(G, seq)
        assert len(seq) - 1 >= sum(len(path) - 1 for path in selected)
        checks["linked-rail block lifts"] += 1
        # A monotone parallel zigzag, including opposite orientations.
        G = nx.Graph()
        rails = [list(range(n)), list(range(n, 2*n))]
        for p in rails:
            nx.add_path(G, [s, *p, t])
        m = rng.randrange(3, 14)
        tips = [sorted(rng.sample(p, m)) for p in rails]
        if rng.randrange(2):
            tips[1].reverse()
        walk = []
        for i in range(m):
            side = i % 2
            a = tips[side][i]
            b = tips[1 - side][i]
            q = 2*n + i
            nx.add_path(G, [a, q, b])
            if i:
                u = walk[-1]
                step = 1 if u < a else -1
                walk.extend(range(u + step, a, step))
            walk.extend([a, q, b])
        G.remove_node(t)
        assert nx.is_simple_path(G, walk)
        assert any(set(walk) <= C for C in nx.biconnected_components(G))
        checks["monotone zigzags"] += 1


def split_roots():
    for _ in range(2000):
        n = rng.randrange(5, 90)
        F = nx.Graph()
        F.add_node(0)
        for i in range(1, n):
            F.add_edge(rng.randrange(i), i)
        # Split any target, then identify target copies by region.
        records = []
        g = rng.randrange(1, 12)
        for u, v in F.edges():
            if rng.randrange(2):
                u, v = v, u
            records.append((u, v, rng.randrange(g)))
        H = nx.Graph()
        H.add_edges_from((u, (v, i)) for u, v, i in records)
        J = nx.Graph()
        J.add_edges_from((u, ("idx", i)) for u, v, i in records)
        assert nx.is_forest(H)
        cost = len({(v, i) for u, v, i in records}) - len({i for u, v, i in records})
        rank = J.number_of_edges() - len(J) + nx.number_connected_components(J)
        assert rank <= cost
        checks["nonremote target splits"] += 1


if __name__ == "__main__":
    source_and_attachment_groups()
    turns()
    split_roots()
    for name in sorted(checks):
        print(name, checks[name])
    print("All checks passed")
