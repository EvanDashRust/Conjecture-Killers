"""Finite geometry, gap and residue checks for the short-cover obstruction."""
from collections import Counter
from itertools import combinations
import networkx as nx

counts = Counter()


def construction(k, h=8):
    m = (k + 1) * h
    H = set(range(m))
    G = nx.complete_graph(m)
    paths = []
    for i in range(m):
        p = list(range(len(G), len(G) + 2 * k + 3))
        paths.append(p)
        nx.add_path(G, p)
        x = i // h
        y = ((i + 1) % m) // h
        color = [x] + [(x + 1) % (k + 1)] * k + [0]
        color += [(y + 1) % (k + 1)] * k + [y]
        for j, t in enumerate(p):
            G.add_edges_from((t, hub) for hub in range(h*color[j], h*(color[j]+1)))
    route = []
    for i, p in enumerate(paths):
        route += [i] + p
    assert nx.is_simple_path(G, route) and len(route) == len(G)
    assert G.has_edge(route[0], route[-1])
    u, v = paths[0][k:k + 2]
    G.remove_edge(u, v)
    assert nx.is_biconnected(G)
    for a, b in G.edges:
        if {u, v}.isdisjoint({a, b}):
            first = [a, b]
            if a not in H:
                first.insert(0, min((set(G[a]) & H) - {b}))
            if b not in H:
                first.append(min((set(G[b]) & H) - {first[0]}))
            assert first[0] in H and first[-1] in H
            p = min((set(G[u]) & H) - set(first))
            q = min((set(G[v]) & H) - set(first) - {p})
            route = [u, p] + first + [q, v]
        else:
            x, y = (u, v) if u in (a, b) else (v, u)
            z = b if a == x else a
            route = [x, z]
            if z not in H:
                route.append(min(set(G[z]) & H))
            target = min((set(G[y]) & H) - {route[-1]})
            route += [target, y]
        assert nx.is_simple_path(G, route)
        assert len(route) <= 8 and {a, b} <= set(route)
        assert any({x, y} == {a, b} for x, y in zip(route, route[1:]))
        counts["covered base edges"] += 1
    # Every admissible trimming of one block moves 0, 1 or 2 tokens
    # by exactly one step per nonempty trimmed end.
    for i, p in enumerate(paths):
        for a in range(k + 1):
            for b in range(k - a + 1):
                x = (i // h + int(a > 0)) % (k + 1)
                y = (((i + 1) % m) // h + int(b > 0)) % (k + 1)
                assert all(j // h == x for j in set(G[p[a]]) & H)
                assert all(j // h == y for j in set(G[p[-1 - b]]) & H)
                counts["endpoint-color trims"] += 1
    # Exact global conservation check: enumerate reachable (loss, residue).
    states = {(0, 0)}
    options = {(a+b, int(a > 0)+int(b > 0)) for a in range(k+1) for b in range(k-a+1)}
    for _ in paths:
        states = {(n+j, (r+s) % (k+1)) for n, r in states for j, s in options if n+j <= k}
    assert all(n == 0 or r for n, r in states)
    counts["trimmed global states"] += len(states)


def residue_tests():
    for t in range(1, 1001):
        b = (64*(t+1)).bit_length()
        Q = 2**b - 1
        r = 3*2**(b-4)
        assert r >= 2*t + 1
        for j in range(2*t+1):
            x = 2*r+j
            assert x < Q and x & (x-1)
            if j <= t:
                x = r+j
                assert x < Q and x & (x-1)
            counts["residue checks"] += 1
    for t in range(1, 9):
        G = nx.Graph()
        cur = 0
        for _ in range(t):
            G.add_edge(cur, cur+1)
            nx.add_cycle(G, [cur+1, cur+2, cur+3])
            cur += 3
        G.add_edge(cur, cur+1)
        routes = list(nx.all_simple_paths(G, 0, cur+1))
        assert len(routes) == 2**t
        assert {len(p)-1 for p in routes} == set(range(2*t+1, 3*t+2))
        counts["actual arm options"] += len(routes)


if __name__ == "__main__":
    for k in range(2, 15):
        construction(k)
    residue_tests()
    for name in sorted(counts):
        print(name, counts[name])
    print("All checks passed")
