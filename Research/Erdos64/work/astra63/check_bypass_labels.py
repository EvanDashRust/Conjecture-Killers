"""Small route tests and an independent simple-cycle enumeration (Python 3.10+)."""
from collections import Counter
from itertools import combinations, product

assert __debug__


def restoration():
    # Gap numbering starts with 0 = prefix. Insert one private bypass
    # in each chosen gap with loss two. Place a designated used terminal
    # in each of r distinct gaps and unused bypasses in every other gap.
    tests = 0
    for order in ((1, 2), (1, 3, 2, 4), (1, 6, 7, 4, 5, 2, 3, 8)):
        r = len(order) // 2
        gaps = range(2 * r + 1)
        for used in combinations(gaps, r):
            for lengths in product((9, 17), repeat=r):
                # P has length 4 per gap. Each bypass uses two edges.
                end = 4 * (2 * r + 1)
                paths = {}
                for j in gaps:
                    a = 4 * j
                    paths[j] = ([a, ('detour', j), a + 4] if j in used
                                else list(range(a, a + 5)))
                route = list(paths[0])
                for e, (i, j) in enumerate(zip(order[::2], order[1::2])):
                    assert route[-1] == 4 * i
                    L = lengths[e]
                    ear = [('arm', e, a) for a in range(1, L)]
                    ear[L // 2] = 4 * used[e] + 2
                    route.extend(ear + [4 * j])
                    nxt = order[2 * e + 2] if e + 1 < r else j + 1
                    assert abs(nxt - j) == 1
                    seg = paths[min(j, nxt)][::nxt - j]
                    assert seg[0] == route[-1]
                    route.extend(seg[1:])
                assert route[0] == 0 and route[-1] == end
                assert len(route) == len(set(route))
                assert len(route) - 1 >= end - 4 * r + sum(lengths) - 2 * r
                tests += 1
    return tests


def control(D):
    rim = 7 * D
    graph = [set() for _ in range(rim)]

    def new():
        graph.append(set())
        return len(graph) - 1

    def edge(a, b):
        assert a != b and b not in graph[a]
        graph[a].add(b)
        graph[b].add(a)

    for i in range(rim):
        edge(i, (i + 1) % rim)
    for x in range(3 * D, 3 * D + D // 8):
        arm = [x] + [new() for _ in range(5 * D // 4 - 1)] + [0]
        for a, b in zip(arm, arm[1:]):
            edge(a, b)
        s = D // 4
        other = [arm[1]] + [new() for _ in range(s)] + [arm[s + 1]]
        for a, b in zip(other, other[1:]):
            edge(a, b)
        w = new()
        edge(other[1], w)
        edge(w, other[2])
        patch = set(other + arm[1:s + 2] + [w])
        for a, b in combinations(sorted(patch), 2):
            menu = set()
            stack = [(a, {a})]
            while stack:
                t, visited = stack.pop()
                if t == b:
                    menu.add(len(visited) - 1)
                else:
                    stack.extend((u, visited | {u}) for u in (graph[t] & patch) - visited)
            assert any(p + 1 in menu for p in menu)
        for i in range(s + 2, 2 * s):
            v = new()
            edge(arm[i], v)
            edge(v, arm[i + 1])
    return graph


def circuits(G):
    # Unique smallest vertex first, then one of the two orientations.
    out = Counter()
    for start in range(len(G)):
        path = [start]
        seen = {start}

        def visit(v):
            for w in G[v]:
                if w == start and len(path) >= 3 and path[1] < v:
                    out[len(path)] += 1
                elif w > start and w not in seen:
                    path.append(w)
                    seen.add(w)
                    visit(w)
                    seen.remove(w)
                    path.pop()

        visit(start)
    return out


def predicted(D):
    s = D // 4
    prices = Counter((5 * D // 4 + i) for i in (0, 1, 2))
    for _ in range(s - 2):
        prices.update({k + 1: n for k, n in list(prices.items())})
    tips = range(3 * D, 3 * D + D // 8)
    counts = Counter({7 * D: 1, 3: len(tips) * (s - 1),
                      2 * s + 1: len(tips), 2 * s + 2: len(tips)})
    for x in tips:
        for d in (x, 7 * D - x):
            for p, a in prices.items():
                counts[p + d] += a
    for x, y in combinations(tips, 2):
        for p, a in prices.items():
            for q, b in prices.items():
                counts[p + q + y - x] += a * b
    return counts


if __name__ == "__main__":
    print("restoration comparisons", restoration())
    for D in (16, 32, 64, 128, 256):
        c = predicted(D)
        assert max(c) == 7 * D and c[max(c)] == 1
        assert all(L & (L - 1) for L in c)
        if D == 16:
            G = control(D)
            assert circuits(G) == c
            print("physical DFS", len(G), "vertices", sum(c.values()), "cycles")
        print("D", D, "distinct lengths", len(c), "maximum", max(c))
