"""Check physical rectangle choices and a small dyadic-free adjustable scaffold."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random


def add_path(graph, vertices):
    for a, b in zip(vertices, vertices[1:]):
        graph[a].add(b)
        graph[b].add(a)


def path_between(a, b, length, label):
    return [a, *((label, i) for i in range(1, length)), b]


def tiny_ladder(r, seed):
    rng = Random(seed)
    graph = defaultdict(set)
    rows = [list(range(row * r, (row + 1) * r)) for row in range(2)]
    pairs = list(zip(*rows))
    rails = [list(zip(row, row[1:])) for row in rows]
    incident = defaultdict(list)
    for a, b in pairs + rails[0] + rails[1]:
        incident[a].append(b)
        incident[b].append(a)
    pos = {}
    center = {}
    for v, neighbors in incident.items():
        coords = rng.sample(range(8), len(neighbors))
        center[v] = sorted(coords)[len(coords) // 2]
        add_path(graph, [(v, i) for i in range(8)])
        pos.update({(v, w): i for w, i in zip(neighbors, coords)})

    routes = {}
    for a, b in pairs + rails[0] + rails[1]:
        ia, ib = pos[a, b], pos[b, a]
        start, stop = (a, ia), (b, ib)
        base = rng.randint(2, 6)
        for gain in [0, 2]:
            p = path_between(start, stop, base + gain, ("link", a, b, gain))
            add_path(graph, p)
            ca, cb = center[a], center[b]
            sa, sb = 1 if ca < ia else -1, 1 if ib < cb else -1
            left = [(a, i) for i in range(ca, ia, sa)]
            right = [(b, i) for i in range(ib, cb, sb)] + [(b, cb)]
            lifted = left + p[:-1] + right
            routes[a, b, gain] = lifted
            routes[b, a, gain] = lifted[::-1]

    def base(a, b):
        return len(routes[a, b, 0]) - 1

    s = [0]
    for i in range(r - 1):
        s.append(s[-1] + sum(base(row[i], row[i + 1]) for row in rows))
    rung = [base(a, b) for a, b in pairs]
    checked = 0
    for i, j in combinations(range(r), 2):
        tour = rows[0][i:j+1] + rows[1][i:j+1][::-1] + [rows[0][i]]
        sides = list(zip(tour, tour[1:]))
        H = s[j] - s[i] + rung[i] + rung[j]
        assert (H % 2 == 0) == ((s[i] + rung[i]) % 2 == (s[j] + rung[j]) % 2)
        for changes in range(len(sides) + 1):
            cycle = []
            for k, (a, b) in enumerate(sides):
                cycle.extend(routes[a, b, 2 if k < changes else 0][:-1])
            assert len(cycle) == len(set(cycle)) == H + 2 * changes
            assert all(b in graph[a] for a, b in zip(cycle, cycle[1:] + cycle[:1]))
            checked += 1
    return checked


def check_k4():
    graph = defaultdict(set)
    for a, b in combinations(range(4), 2):
        for p in [12, 14]:
            add_path(graph, path_between(a, b, p, (a, b, p)))
    vertices = list(graph)
    idx = {v: i for i, v in enumerate(vertices)}
    counts = Counter()

    def search(start, v, path, used):
        for w in graph[v]:
            if w == start and len(path) >= 3 and idx[path[1]] < idx[path[-1]]:
                counts[len(path)] += 1
            elif idx[w] > idx[start] and w not in used:
                search(start, w, path + [w], used | {w})

    for v in vertices:
        search(v, v, [v], {v})
    assert set(counts) == {26, 36, 38, 40, 42, 48, 50, 52, 54, 56}
    assert not any(l & (l-1) == 0 for l in counts)
    print("K4 with 12/14 paths:", len(graph), "vertices; degree counts",
          sorted(Counter(map(len, graph.values())).items()), "cycle histogram",
          sorted(counts.items()))


if __name__ == "__main__":
    n = sum(tiny_ladder(r, seed) for r in [3, 6, 9] for seed in range(24))
    print("physical rectangle lengths and simplicity checked:", n)
    check_k4()

