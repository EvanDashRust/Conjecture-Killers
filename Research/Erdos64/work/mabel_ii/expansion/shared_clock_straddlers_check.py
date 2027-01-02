"""Run python -B shared_clock_straddlers_check.py with NetworkX."""
from random import Random
import networkx as nx

rng = Random(756127)


def witnesses():
    tests = 0
    for _ in range(600):
        g = nx.Graph()
        V = range(14)
        p, q = (rng.sample(V, rng.randint(1, 9)) for _ in range(2))
        v, w = rng.choice(p), rng.choice(q)
        if v == w:
            continue
        ends = {p[0], p[-1], q[0], q[-1]}
        nx.add_path(g, p)
        nx.add_path(g, q)
        g.add_edges_from([(-1, v), (-1, w)])
        g.add_edges_from([(-2, a) for a in ends])
        assert nx.node_connectivity(g, -1, -2) >= 2
        routes = list(nx.node_disjoint_paths(g, -1, -2))
        assert len(routes) == 2
        trimmed = []
        for route in routes:
            j = next(i for i, x in enumerate(route) if x in ends)
            trimmed.append(route[1:j + 1])
        assert set(trimmed[0]).isdisjoint(trimmed[1])
        tests += 1
    return tests


def leaf_move():
    tested = 0
    for g in nx.graph_atlas_g()[::7]:
        if len(g) < 3 or not nx.is_connected(g):
            continue
        # Open connected sites of U, sites -1 and -2 are the old joint
        # and the passive label, respectively.
        for u in (0, len(g)-1):
            h = g.copy()
            h.add_edges_from([(-1, u), (u, -2)])
            for x in set(g) - {u}:
                h.add_edge(-1, x)
                assert any(len(p) > 3 for p in nx.all_simple_paths(h, -1, -2))
                h.remove_edge(-1, x)
            for c in nx.connected_components(g.subgraph(set(g) - {u})):
                assert set(nx.node_boundary(h, c)) == {u}
                tested += 1
    return tested


def frequencies():
    spent = left = 0
    for n in (100, 200, 300, 400):
        edges = set()
        for k in range(100 * n):
            a = rng.randrange(n // 2) if rng.randrange(40) else rng.randrange(n)
            b = rng.randrange(3*n // 4) if rng.randrange(35) else rng.randrange(n)
            edges.add((a, b, k))
        initial = len(edges)
        t = initial // (10*n)
        first, second = set(), set()
        while True:
            all_count = [0]*n
            assigned = [0]*n
            for a, b, _ in edges:
                all_count[a] += 1
                all_count[b] += b != a
                assigned[a] += 1
            weak = {i for i in range(n) if 0 < all_count[i] < t}
            rare = {i for i in range(n) if 0 < assigned[i] < t}
            if not weak and not rare:
                break
            assert not (first & weak or second & rare)
            first.update(weak)
            second.update(rare)
            edges = {(a, b, k) for a, b, k in edges
                     if a not in weak | rare and b not in weak}
        assert initial - len(edges) <= 2*t*n
        spent += initial-len(edges)
        left += len(edges)
    assert spent > 0
    return spent, left


def collars():
    tested = 0
    for R in range(10, 75, 3):
        length = 6*R
        for d in range(int(R//2)+1):
            for start in range(2*R, length-2*R+1, 5):
                for t in (start-d, start+d):
                    assert 2*min(t, length-t) >= 3*R
                    for arrival in (t-R//4, t+R//4):
                        assert min(arrival, length-arrival) >= R
                        tested += 1
    return tested


if __name__ == "__main__":
    print("Two distinct surviving joints", witnesses())
    print("Two-edge passive label components", leaf_move())
    print("Frequency removals and retained assignments", frequencies())
    print("Collar and straddler margins", collars())
