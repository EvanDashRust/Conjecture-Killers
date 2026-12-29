"""Topology tests for the maximal disjoint short-path cut in shared_ladder.md."""

from random import Random

RNG = Random(644120)


def edge(graph, x, y):
    graph[x].add(y)
    graph[y].add(x)


def short_paths(graph, order, cap, forbidden=()):
    off = set(forbidden)
    for start in order:
        if start in off:
            continue
        pending = [(start,)]
        while pending:
            p = pending.pop()
            if len(p) > cap:
                continue
            for x in sorted(graph[p[-1]] - off - set(p)):
                if x in order:
                    if abs(order[x] - order[start]) >= 5:
                        yield p + (x,)
                else:
                    pending.append(p + (x,))


def check(graph, order, cap):
    short = {}
    for path in short_paths(graph, order, cap):
        short.setdefault(path[0], path)
    if not short:
        return (0, 0, 0)
    selected, z = set(), set()
    for path in short_paths(graph, order, 2 * cap):
        if order[path[0]] in selected or z.intersection(path):
            continue
        z.update(path)
        selected.add(order[path[0]])
    assert len(z) <= (2 * cap + 1) * len(selected)
    arms = 0
    collisions = 0
    for residue in range(8):
        seen_starts, seen_open, seen_ends = set(), set(), set()
        for x, p in short.items():
            name = order[x]
            if name % 8 != residue or name in selected or x in z or name in seen_starts:
                continue
            seen_starts.add(name)
            assert z.intersection(p)
            j = next(i for i, v in enumerate(p) if v in z)
            assert j >= 1
            assert not seen_open.intersection(p[:j])
            assert not set(order).intersection(p[1:j])
            seen_open.update(p[:j])
            arms += 1
            collisions += int(p[j] in seen_ends)
            seen_ends.add(p[j])
    return len(selected), arms, collisions


def checks():
    counts = [0, 0, 0]
    for _ in range(500):
        n, m = RNG.randint(12, 35), RNG.randint(1, 9)
        order = {v: v // 2 for v in range(n)}
        graph = [set() for _ in range(n + m)]
        for x in order:
            if RNG.random() < 0.75:
                edge(graph, x, RNG.randrange(n, n + m))
            if RNG.random() < 0.20:
                y = RNG.choice([z for z in order if z != x])
                edge(graph, x, y)
        for y in range(n + 1, n + m):
            edge(graph, y, RNG.randrange(n, y))
        out = check(graph, order, RNG.randint(1, 5))
        counts = [x + y for x, y in zip(counts, out)]
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("random sectors 500")
    print("matched supports, private arms, repeated labels", *checks())
    for power in range(1, 12):
        h = 2**power
        for n in range(h, h + 25):
            points = list(range(0, 8 * n, 8))
            assigned = [v + 1 for v in points]
            for k in range(0, len(points) - 4, 5):
                assert points[k] < assigned[k + 1] < assigned[k + 2] < assigned[k + 3] < points[k + 4]
    print("separated starts and ordered triple choices OK")
