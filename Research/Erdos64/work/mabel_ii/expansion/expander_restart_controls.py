"""Adversarial controls for projections, terminal windows and forward access."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random
import networkx as nx


def scheduler():
    rng, C = Random(5736), Counter()
    for _ in range(250):
        h = rng.randrange(6, 51)
        t = rng.randrange(2, 25)
        S = 10**6*(h+1)**2*(t+1)
        seen = Counter()
        steps = []
        for j in range(h):
            if rng.randrange(6) == 0:
                steps.append((rng.randrange(t, S), 0, t))
                continue
            M = S << rng.choice([0, 2, 2, 2, 7, 10, 19, 23])
            seen[M] += 1
            H = M//(1000*seen[M]**2)
            assert H > t
            steps.append((rng.randrange(M, 2*M), M, 2*H))
            if seen[M] > 1:
                C["reuse"] += 1
        for l, u in combinations(range(h+1), 2):
            m = max(M for _, M, _ in steps[l:u])
            if m:
                assert 100*sum(cost for _, _, cost in steps[l:u]) < m
                C["ranges"] += 1
        U, total = S, Fraction(1)
        for length, M, step in reversed(steps):
            H = step//2 if M else 0
            total *= Fraction(U+length, max(U, H))
            U += length
        assert total <= 18000**h
        C["budgets"] += 1
    print("Forward geometry", C["reuse"], "repeated scales", C["ranges"],
          "contiguous ranges", C["budgets"], "rational products")


def earliest(G, x, B, t):
    # Weighted edges stand for chains. No active start has an unlisted
    # exit in the middle of one of those chains.
    H = G.subgraph((set(G)-B) | {x})
    d = nx.single_source_dijkstra_path_length(H, x)
    return min(d[z]+G[z][y]["weight"] for y in B-{x}
               for z in G[y] if z not in B and z in d
               and d[z]+G[z][y]["weight"] >= t)


def access():
    rng, C = Random(83643), Counter()
    t = 17
    for trial in range(72):
        h = rng.randrange(3, 10)
        S = 10**6*(h+1)**2*(t+1)
        scales = [S << rng.choice((0, 0, 1, 4)) for _ in range(h)]
        G, records = nx.Graph(), []
        old = {(i, s, 0) for i in (0, 1) for s in ("x", "z")}
        nx.add_path(G, sorted(old), weight=1)
        for i in (0, 1):
            B = set(old)
            for k, m in enumerate(scales, 1):
                H = m//(1000*(h+1))
                s = (i, "x", k-1)
                v, z = (i, "x", k), (i, "z", k)
                G.add_weighted_edges_from([(s, v, H), (v, z, 1),
                                           (z, (i, "z", k-1), m-H-1)])
                records.append((s, B.copy(), m))
                B.update([v, z])
        for x, B, m in records:
            assert earliest(G, x, B, t) == m
            C["intact"] += 1
        k = rng.randrange(1, h+1)
        G.add_edge((0, "x", h), (1, "x", k), weight=2*t)
        assert any(earliest(G, x, B, t) < m for x, B, m in records)
        C["later" if k == h else "earlier"] += 1
    print("Historical minima", C["intact"], "before extensions",
          C["later"], "current and", C["earlier"], "earlier collisions")


def collars():
    rng, C = Random(90575), Counter()
    for _ in range(128):
        H = 65536
        candidates = []
        for j in range(4, 10):
            s = 1 << j
            for x in range(H//8, 7*H//8, s):
                if rng.randrange(203) == 0:
                    candidates.append((s, x))
        selected = []
        for s, x in sorted(candidates, reverse=True):
            if all(abs(x-y)>5*(s+t) for t, y in selected):
                selected.append((s, x))
        assert sum(s for s, _ in selected) <= H
        for s, x in candidates:
            assert any(abs(x-y)+s <= 15*t for t, y in selected)
            C["covered"] += 1
        for (s, x), (t, y) in combinations(selected, 2):
            assert abs(x-y)>2*(s+t)
            C["pairs"] += 1
    print("Regularity", C["covered"], "bad blocks covered",
          C["pairs"], "separated pairs")


def terminal_rail():
    rng, C = Random(7378), Counter()
    u = 3
    for _ in range(12):
        n = 1601
        G = nx.path_graph(n)
        # The original rail 0..1600 is not geodesic after the extra chords.
        exposed = set()
        for j in range(4):
            x = rng.randrange(n)
            y = rng.randrange(n)
            if abs(y-x) >= 2:
                G.add_edge(x, y)
                exposed.update((x, y))
        for j in range(22):
            x = rng.randrange(n-5)
            P = [x] + list(range(len(G), len(G)+4)) + [x+5]
            nx.add_path(G, P)
        retained = []
        ends = exposed | {0, n-1}
        for i in range(0, n-u, 8*u):
            if min(abs(i-z) for z in ends) <= 51*u:
                continue
            dist = nx.single_source_shortest_path_length(G, i, cutoff=20*u)
            assert dist[i+u] == u
            assert all(abs(x-i) <= a for x, a in dist.items() if x < n)
            ball = set(nx.multi_source_dijkstra_path_length(
                G, range(i, i+u+1), cutoff=3*u, weight=None))
            assert all(ball.isdisjoint(B) for B in retained)
            retained.append(ball)
            C["tiles"] += 1
    print("Terminal displacement", C["tiles"], "disjoint clean sections")


def projection():
    C = Counter()
    for length in range(4, 32, 2):
        X, labels = nx.Graph(), []
        for j in range(length):
            labels.append({(j, 0), (j, 1)})
            X.add_edge((j, 0), (j, 1))
        for j in range(length):
            # Actual intercluster approaches, with a private interior.
            nx.add_path(X, [(j, 1), (j, 2), ((j+1) % length, 0)])
        for j in range(0, length, 2):
            F = X.copy()
            F.remove_edge((j, 0), (j, 1))
            P = nx.shortest_path(F, (j, 0), (j, 1))
            assert len(P)-1 == 3*length-1
            assert len(P) == len(set(P))
            assert set(P[1:-1]).isdisjoint(labels[j])
            C["returns"] += 1
    print("Projection", C["returns"], "short-cycle returns to a source")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    scheduler()
    access()
    collars()
    terminal_rail()
    projection()
