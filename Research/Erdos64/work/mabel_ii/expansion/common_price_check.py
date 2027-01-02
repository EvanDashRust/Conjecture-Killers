"""Independent finite tests of common locations for prescribed terminal pairs."""
from itertools import combinations
from collections import Counter
from random import Random
import networkx as nx

stats = Counter()
rng = Random(64621)


def rooted_joints():
    for J in nx.graph_atlas_g():
        if not 4 <= len(J) <= 6 or nx.node_connectivity(J) < 3:
            continue
        for a, b in combinations(J, 2):
            B = J.copy()
            existing = B.has_edge(a, b)
            if existing:
                B.remove_edge(a, b)
            sets = [set(tuple(sorted(t)) for t in zip(p, p[1:]))
                    for p in nx.all_simple_paths(B, a, b)]
            for f in (e for e in B.edges if not set(e) & {a, b}):
                good = [s for s in sets if f in s]
                assert good
                fail = set(B.edges)-set.union(*good)
                assert len(fail) <= int(existing)
                for g in fail:
                    H = B.copy()
                    H.remove_edges_from((g, f))
                    assert not nx.is_connected(H)
                stats["prescribed pairs and rich edges"] += 1
                stats["incompatible anchors"] += len(fail)
                if not existing:
                    stats["new markers"] += 1


def one_ear():
    for _ in range(130):
        J = nx.wheel_graph(rng.randrange(5, 11))
        B = nx.Graph()
        for i, (a, b) in enumerate(J.edges):
            nx.add_path(B, [a, (i, 1), (i, 2), (i, 3), b])
        u, v = rng.sample([x for x in B if isinstance(x, tuple)], 2)
        route = [u, "r", "q", v]
        H = B.copy()
        nx.add_path(H, route)
        assert nx.is_biconnected(H)
        tags = set(J)
        assert len([x for x in route[1:-1] if H.degree(x) == 2]) == 2
        if u[0] == v[0]:
            stats["one-ear parallel priority"] += 1
            a, b = list(J.edges)[u[0]]
            path = next(p for p in nx.all_simple_paths(H, a, b)
                        if "q" in p and set(p) & tags == {a, b})
            assert "r" in path
        else:
            Q = nx.Graph()
            for x in H:
                if H.degree(x) == 2:
                    continue
                for y in H[x]:
                    previous, current = x, y
                    while H.degree(current) == 2:
                        previous, current = current, next(z for z in H[current] if z != previous)
                    Q.add_edge(x, current)
            assert nx.node_connectivity(Q) >= 3 and Q.has_edge(u, v)
            stats["ear gives distinct torso link"] += 1


def intervals():
    for g in (1, 2, 3, 5, 12, 20):
        for h in (1, 5, 9, 41, 82):
            S = rng.randint(g+2, g+40)
            R = [rng.randint(1, 100000)]
            for i in range(h+2*S+10):
                R.append(R[-1]+rng.randint(1, g))
            shifts = {v+k for v in R for k in range(g+1)}
            b = R[0]+S
            for u in range(S+1):
                assert all(a-u in shifts for a in range(b, b+h+1))
                stats["short flanks with common location"] += 1


if __name__ == "__main__":
    rooted_joints()
    one_ear()
    intervals()
    for key in sorted(stats):
        print(key, stats[key])
