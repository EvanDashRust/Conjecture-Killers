"""Run with python -B. Finite checks for shared_fan_regions.md."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random
import networkx as nx

rng = Random(20270102)


def colors():
    tests = rows = crossings = rerouted = 0
    for d in range(2, 18):
        n = 2*d
        for _ in range(16):
            g = nx.Graph()
            layers = [list(range(n)) for _ in range(6)]
            for layer in layers[1:]:
                rng.shuffle(layer)
            cells = [[j*n+i for j in range(7)] for i in range(n)]
            for q in cells:
                nx.add_path(g, q)
            for i in range(n):
                # Arms interlace the cells but are mutually disjoint off -1.
                arm = [-1] + [j*n+layer[i] for j, layer in enumerate(layers)] + [6*n+i]
                nx.add_path(g, arm)
                crossings += sum(layer[i] != i for layer in layers)
            for j in range(d):
                t = -10-j
                g.add_edge(t, -2)
                for i in [2*j, 2*j+1]:
                    g.add_edge(t, rng.choice(cells[i]))
            delivery = list(nx.node_disjoint_paths(g, -1, -2))
            assert len(delivery) == d
            served = set()
            for p in delivery:
                j = -10-p[-2]
                assert 0 <= j < d and j not in served
                served.add(j)
                assert p[-3] % n in {2*j, 2*j+1}
                rerouted += (p[1] % n != p[-3] % n)
            tests += 1
            rows += d
    assert crossings > 0 and rerouted > 0
    print("Color systems", tests, "orders served", rows, "crossings", crossings,
          "changed entrance index", rerouted)


def protected():
    totals = Counter()
    for _ in range(12):
        m = 240
        g = nx.Graph()
        third = -3
        cells, arms, center = {}, {}, {}
        perm = list(range(m))
        rng.shuffle(perm)
        while any(i == j for i, j in enumerate(perm)):
            rng.shuffle(perm)
        for i in range(m):
            cells[i] = [10*i+j for j in range(3)]
            center[i] = -1-i % 2
            a, b, c = cells[i]
            nx.add_path(g, [a, b, c, third])
            g.add_edge(10*i+9, c)
            if i % 3 == 0:
                g.add_edge(center[i], a)
            if i % 5 == 0:
                g.add_edge(c, 10*((i+1) % m)+2)
        for i in range(m):
            arms[i] = [center[i], 10*i+3, cells[perm[i]][1], 10*i+4, 10*i+5, 10*i]
            nx.add_path(g, arms[i])
        inside = [set(q[1:]) for q in arms.values()]
        assert sum(map(len, inside)) == len(set().union(*inside))
        labels = {i: set().union(*(g[v] for v in cells[i]))-set(cells[i]) for i in cells}
        r = max(map(len, labels.values()))
        assert r <= 8
        h = nx.Graph()
        h.add_nodes_from(cells)
        arrows = Counter()
        for i in range(m):
            for j in range(m):
                if i == j:
                    continue
                if labels[i] & (set(arms[j][1:]) | set(cells[j])):
                    arrows[i] += 1
                    h.add_edge(i, j)
        assert max(arrows.values()) <= 2*r
        color = nx.greedy_color(h, strategy="smallest_last")
        assert len(set(color.values())) <= 4*r+1
        keep, n = Counter(color.values()).most_common(1)[0]
        assert n*(4*r+1) >= m
        selected = [i for i in range(m) if color[i] == keep]
        lifts = []
        for i in selected:
            arm = arms[i]
            k = next(j for j, v in enumerate(arm) if v in labels[i])
            endpoint = arm[k]
            assert endpoint in {arm[0], arm[-2]}
            for j in selected:
                if j != i:
                    assert not set(arm) & set(cells[j])
            q = arm[:k+1] + cells[i] + [third]
            assert nx.is_simple_path(g, q) and len(q)-1 in {4, 8}
            totals["immediate" if k == 0 else "prefix"] += 1
            lifts.append(q)
        groups = defaultdict(list)
        for q in lifts:
            groups[q[0], len(q)].append(q)
        for q, p in combinations(lifts, 2):
            assert set(q) & set(p) == {q[0], q[-1]} & {p[0], p[-1]}
        for pack in groups.values():
            for q, p in combinations(pack, 2):
                circ = q + p[-2:0:-1]
                assert nx.is_simple_path(g, circ) and g.has_edge(circ[-1], circ[0])
                assert len(circ) in {8, 16}
                totals["parallel power closures"] += 1
        totals["conflicts"] += h.number_of_edges()
        totals["systems"] += 1
    for key in ("immediate", "prefix", "parallel power closures"):
        assert totals[key]
    for key in sorted(totals):
        print(key, totals[key])


if __name__ == "__main__":
    colors()
    protected()
