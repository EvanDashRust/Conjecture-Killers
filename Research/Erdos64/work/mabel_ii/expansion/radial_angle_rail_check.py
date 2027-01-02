"""Local coverage and access checks for radial_angle_rail.md."""
from itertools import product
from random import Random

import networkx as nx

rng = Random(202701021107)
totals = dict(families=0, replacements=0, recycled=0, access=0)


def test(n, assignments):
    """The original path is [0,...,n-1], other numbers are outside sites."""
    intervals = []
    covered = set()
    edges = {tuple(sorted((i, i+1))) for i in range(n-1)}
    for a, b in assignments.items():
        assert a != b and abs(a-b) > 1
        edges.add(tuple(sorted((a, b))))
    totals["families"] += 1
    while True:
        path = [0]
        internal = set()
        targets = set()
        for l, r, w in sorted(intervals):
            assert l >= path[-1]
            path.extend(range(path[-1]+1, l+1))
            internal.update(range(l+1, r))
            if w is not None:
                targets.add(w)
                path.append(w)
            path.append(r)
        path.extend(range(path[-1]+1, n))
        assert len(path) == len(set(path))
        assert all(tuple(sorted(e)) in edges for e in zip(path, path[1:]))
        assert covered == {j for l, r, _ in intervals for j in range(l, r+1)}
        assert internal <= covered
        direct = []
        spare = {}
        for a, w in assignments.items():
            if a in covered:
                continue
            assert w not in targets
            if w in path:
                direct.append((min(a, w), max(a, w), None))
            else:
                spare.setdefault(w, []).append(a)
        if direct:
            l, r, z = rng.choice(direct)
        else:
            pairs = [(min(ends), max(ends), w) for w, ends in spare.items() if len(ends)>1]
            if not pairs:
                assert all(len(q)==1 for q in spare.values())
                assert not set(spare).intersection(path)
                return
            l, r, z = rng.choice(pairs)
            if z<n:
                assert z in covered
                totals["recycled"] += 1
        before = set(covered)
        intervals = [(i,j,w) for i,j,w in intervals if j<=l or i>=r]
        intervals.append((l,r,z))
        covered.update(range(l,r+1))
        assert before < covered
        totals["replacements"] += 1


def test_access():
    for _ in range(180):
        n = rng.randrange(5, 10)
        p = 0.17
        H = nx.path_graph(n)
        for u in range(n):
            for v in range(u+2,n):
                if rng.random() < p:
                    H.add_edge(u, v)
        for u, v in H.edges:
            H[u][v]["weight"] = rng.randrange(1, 12)

        def weight(path):
            return sum(H[x][y]["weight"] for x,y in zip(path,path[1:]))

        paths = list(nx.all_simple_paths(H, 0, n-1))
        table = {v:min(weight(path) for path in paths if v in path) for v in H}
        for _ in range(12):
            a,b = rng.sample(range(n), 2)
            limit = max(table[a], table[b])
            P = nx.shortest_path(H, a, b, weight="weight")
            assert max(table[v] for v in P) <= limit + weight(P)
            totals["access"] += 1


if __name__ == "__main__":
    for n in range(4,9):
        choices = [[w for w in range(n+1) if abs(i-w)>1] for i in range(1,n-1)]
        for q in product(*choices):
            test(n, dict(enumerate(q,1)))
    for _ in range(480):
        n = rng.randrange(20, 80)
        test(n, {v:rng.choice([w for w in range(n+5) if abs(v-w)>1])
                 for v in range(1, n-1) if rng.randrange(5)})
    test_access()
    print("PASS  ordered intervals, shared destinations, actual route prices")
    print("  ".join("%s=%s" % kv for kv in totals.items()))
