"""Topology controls for common_label_chambers.md, independent of price claims."""

from itertools import combinations, product
from random import Random
from collections import Counter

RNG = Random(640502)


def arm_paths(g, x, y, base_count, proper):
    stack = [(x,)]
    while stack:
        path = stack.pop()
        if path[-1] == y:
            yield path
        elif not proper or len(path) == 1 or path[-1] >= base_count:
            stack.extend(path + (w,) for w in g[path[-1]] if w not in path)


def connected(g, below):
    seen = {below}
    while True:
        more = {w for u in seen for w in g[u] if w >= below}
        if more <= seen:
            return len(seen) == len(g) - below
        seen |= more


def test(g, split, tips, tally):
    paths = {
        (i, j): list(arm_paths(g, i, j, tips, True))
        for i, j in combinations(range(tips), 2)
    }
    same, opposite = [], []
    for (i, j), choices in paths.items():
        assert choices
        if i < split <= j:
            opposite.extend(choices)
        else:
            same.extend(choices)
    h = max((len(path) - 1 for path in same), default=0)
    p = max(len(path) - 1 for path in opposite)
    for first, last in combinations(opposite, 2):
        if set(first).isdisjoint(last):
            assert len(first) + len(last) - 2 <= 2 * h
            tally["two disjoint"] += 1
    for a in range(split):
        for b in range(split, tips):
            assert max(len(path) - 1 for path in paths[a, b]) >= p - 2 * h
            for walk in arm_paths(g, a, b, tips, False):
                tally["full routes"] += 1
                if len(walk) > 2 * p + 1:
                    tally["more than twice"] += 1
                assert len(walk) - 1 <= 2 * p + 2 * h * tips
                indices = [i for i, x in enumerate(walk) if x < tips]
                long = sum(right - left > 2 * h for left, right in zip(indices, indices[1:]))
                assert long <= 2
    tally["chambers"] += 1


def network(c, t, mask, edges):
    g = [set() for _ in range(c + t)]
    for k, (a, b) in enumerate(edges):
        if (mask >> k) & 1:
            g[a].add(b)
            g[b].add(a)
    if any(not g[x] for x in range(t)) or not connected(g, t):
        return None
    return g


def cases():
    tally = Counter()
    for c, t in [(2, 3), (2, 4), (3, 2), (3, 3)]:
        edges = [(a, b) for a, b in combinations(range(c + t), 2) if b >= t]
        for mask in range(1 << len(edges)):
            g = network(c, t, mask, edges)
            if g:
                for split in range(1, t):
                    test(g, split, t, tally)
    for _ in range(80):
        c, t = RNG.randint(3, 6), RNG.randint(3, 5)
        edges = [(a, b) for a, b in combinations(range(c + t), 2) if b >= t]
        mask = sum((1 << i) for i in range(len(edges)) if RNG.random() < 0.35)
        g = network(c, t, mask, edges)
        if g:
            test(g, RNG.randrange(1, t), t, tally)
    return dict(sorted(tally.items()))


def orientation():
    # The chosen paths can visit extra contacts on either side of their own chambers.
    # Adjacent outside turns join the extreme assigned sites, with no repeated site.
    checked = 0
    for n in (2, 4, 6):
        for variants in product(range(4), repeat=n):
            walk = []
            previous = -1
            for i, flags in enumerate(variants):
                here = 4 * i
                side = i % 2
                walk.extend((side, j) for j in range(previous + 1, here + 1))
                if flags & 1:
                    walk.extend([(2, i), (side, here + 1)])
                walk.append((3, i))
                if flags & 2:
                    walk.extend([(1 - side, here), (4, i)])
                walk.append((1 - side, here + 1))
                previous = here + 1
            assert len(walk) == len(set(walk))
            checked += 1
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("physical chamber checks", cases())
    print("ordered weaves visiting extra contacts", orientation())
    print("OK")
