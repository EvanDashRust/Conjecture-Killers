"""Finite checks of the tree and tail constructions, not of the asymptotic theorems."""

from collections import deque
from itertools import product
from random import Random

rng = Random(26410831)


def tree(h, kind):
    # Indices 0..h-1 are rail contacts. Each tree edge bounds the
    # difference of its endpoint heights, so (3) holds by telescoping.
    count = [1, h, h // 3, h - 1][kind]
    coords = [0]
    for _ in range(h - 1):
        coords.append(coords[-1] + rng.randint(1, 3))
    if kind == 1:
        coords += coords[:]
    else:
        coords.extend(rng.randrange(coords[h - 1] + 1) for _ in range(count))
    graph = [[] for _ in coords]

    def add(u, v):
        w = max(1, abs(coords[u] - coords[v])) + rng.randrange(3)
        graph[u].append((v, w))
        graph[v].append((u, w))

    for j in range(1, count):
        add(h + j, h + (j - 1 if kind == 1 else rng.randrange(j)))
    for i in range(h):
        add(i, h + (i if kind == 1 else rng.randrange(count)))

    physical = [0]
    for i in range(1, h):
        extra = rng.randrange(1, 4) if rng.randrange(15) == 0 else 0
        physical.append(physical[-1] + coords[i] - coords[i - 1] + extra)
    info = {}
    for a in range(h):
        todo = deque([(a, {a}, 0)])
        while todo:
            top, path, length = todo.pop()
            if a < top < h:
                g = length - physical[top] + physical[a]
                l = length - coords[top] + coords[a]
                assert l >= 0
                info[a, top] = (length, l, g, path)
            for nxt, cost in graph[top]:
                if nxt not in path:
                    todo.append((nxt, path | {nxt}, length + cost))

    good = [i for i in range(h) if all(
        abs(physical[i] - physical[j]) <= 2 * abs(coords[i] - coords[j])
        for j in range(h))]
    candidates = []
    for i in range(0, len(good) - 2, 3):
        a, b, c = good[i:i + 3]
        arg = max(((a, b), (b, c)), key=lambda p: info[p][1])
        assert info[arg][1] >= 1
        candidates.append(arg)
    if not candidates:
        return 0, 0, 0

    count = len(candidates)
    collisions = used = 0
    chosen = {}
    while candidates:
        p = max(candidates, key=lambda pair: info[pair][1])
        candidates.remove(p)
        lp = info[p][1]
        records = {0}
        r = 1
        for pair in candidates[:]:
            if info[p][3].isdisjoint(info[pair][3]):
                continue
            candidates.remove(pair)
            collisions += 1
            r += 1
            (a, b), (c, d) = sorted((p, pair))
            assert a < b < c < d
            sums = [((a, c), (b, d)), ((a, d), (b, c))]
            equiv = [(t, v) for t, v in sums if
                     info[t][0] + info[v][0] == info[p][0] + info[pair][0]]
            assert equiv
            t, v = equiv[0]
            q = [info[p][k] + info[pair][k] - info[t][k] - info[v][k]
                 for k in (1, 2)]
            assert q == [2 * (coords[c] - coords[b]), 2 * (physical[c] - physical[b])]
            assert 1 <= q[0] <= 2 * lp and 1 <= q[1] <= 4 * lp
            records.add(q[1])
        assert r <= 2 * lp + 1 and 2 * len(records) >= r + 1
        assert all(info[p][3].isdisjoint(info[old][3]) for old in chosen)
        chosen[p] = (r, records)
    total = sum(info[p][1] for p in chosen)
    assert sum(info[p][2] for p in chosen) >= total - (physical[-1] - coords[h-1])
    kept = [p for p, (r, _) in chosen.items() if 2 * r * total >= count * info[p][1]]
    assert sum(chosen[p][0] for p in kept) * 2 >= count
    winner = max(kept, key=lambda p: info[p][1])
    lmax = info[winner][1]
    assert lmax and 4 * total * len(chosen[winner][1]) >= count * lmax
    current, starts = 0, [0]
    entered = set()
    for p in kept:
        if info[p][2] <= 0:
            continue
        assert entered.isdisjoint(info[p][3])
        entered |= info[p][3]
        current += info[p][2]
        if current - starts[-1] > 4 * lmax:
            assert current - starts[-1] <= 5 * lmax
            starts.append(current)
    trans = {s + u for s, u in product(starts, chosen[winner][1])}
    assert len(trans) == len(starts) * len(chosen[winner][1])
    used += len(trans)
    return len(chosen), collisions, used


def tails():
    # Ordered crossing witness 1--6 with fixed tails 0--1, 6--7.
    # A private open path joins the eight distinct contact edges.
    # Enumerate all fixed-end paths, also those visiting other contacts.
    route_count = through = 0
    for _ in range(250):
        graph = [[] for _ in range(16)]
        order = list(range(8))
        rng.shuffle(order)

        def add(a, b, tail=False):
            length = rng.randint(1, 20)
            graph[a].append((b, length, tail))
            graph[b].append((a, length, tail))
            return length

        spokes = [add(i, 8 + order[i]) for i in range(8)]
        path = [add(i, i + 1) for i in range(8, 15)]
        lo, hi = sorted((order[1], order[6]))
        price = spokes[1] + spokes[6] + sum(path[lo:hi])
        both = add(0, 1, True) + add(6, 7, True)
        best = (0, 0)
        todo = [(0, {0}, 0, 0)]
        while todo:
            x, occupied, m, t = todo.pop()
            if x == 7:
                route_count += 1
                through += int(len(occupied & set(range(8))) >= 3)
                assert t <= both
                best = max(best, (m, t))
            else:
                for y, w, tail in graph[x]:
                    if y not in occupied:
                        todo.append((y, occupied | {y}, m + w, t + (w if tail else 0)))
        assert best[0] - best[1] >= best[0] - both >= price
    print("Tail tests", 250, "paths", route_count, "using additional contacts", through)


if __name__ == "__main__":
    sample = [tree(rng.randint(12, 48), j % 4) for j in range(4000)]
    print("Tree samples", len(sample), "winners, collisions, translated terms",
          tuple(sum(col) for col in zip(*sample)))
    tails()
