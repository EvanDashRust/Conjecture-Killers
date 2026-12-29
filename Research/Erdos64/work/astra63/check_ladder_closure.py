"""Finite supports for arbitrary_ladder_matching.md and ladder_closure.md."""

from itertools import permutations, combinations
from random import Random

RNG = Random(649003)


def test_rectangles():
    count = 0
    for n in range(2, 8):
        for order in permutations(range(n)):
            # A rectangle has an interval on each of two disjoint axes, coded by masks.
            intervals = {}
            for i, j in combinations(range(n), 2):
                left = sum(1 << k for k in range(i, j + 1))
                a, b = sorted((order[i], order[j]))
                right = sum(1 << (k + n) for k in range(a, b + 1))
                intervals[i, j] = left | right
            # Any hit set forces at most one surviving match per pair of pieces.
            hit = 0
            for pair in RNG.sample(list(intervals), len(intervals)):
                if not hit & intervals[pair]:
                    hit |= 1 << RNG.choice([k for k in range(2 * n) if intervals[pair] >> k & 1])
            seen = set()
            for x, y in enumerate(order):
                if hit & ((1 << x) | (1 << (n + y))):
                    continue
                bin_left = (hit & ((1 << x) - 1)).bit_count()
                bin_right = (hit & ((1 << (n + y)) - 1)).bit_count()
                assert (bin_left, bin_right) not in seen
                seen.add((bin_left, bin_right))
            # Select disjoint paid rectangles and construct the new walk explicitly.
            system = []
            used = 0
            for pair in RNG.sample(list(intervals), len(intervals)):
                if not used & intervals[pair]:
                    system.append(pair)
                    used |= intervals[pair]
            system.sort()
            path = []
            here = 0
            d = 4
            for i, j in system:
                path.extend(("p", x) for x in range(here, i + 1))
                path.extend(("spoke", i, y) for y in range(1, d))
                sign = 1 if order[i] < order[j] else -1
                path.extend(("q", x) for x in range(order[i], order[j] + sign, sign))
                path.extend(("spoke", j, y) for y in reversed(range(1, d)))
                path.append(("p", j))
                here = j + 1
            path.extend(("p", x) for x in range(here, n))
            assert path[0] == ("p", 0) and path[-1] == ("p", n - 1)
            assert len(path) == len(set(path))
            assert len(path) - 1 >= 2 * d * len(system)
            count += 1
    return count


def test_zone_path():
    used = 0
    for n in range(1, 11):
        for mask in range(1 << n):
            path = []
            targets = []
            for i in range(n):
                color = (mask >> i) & 1
                lo, hi = 6 * i, 6 * i + 6
                if i and ((mask >> (i - 1)) & 1) == color:
                    lo += 1
                path.extend((color, j) for j in range(lo, hi + 1))
                if color:
                    targets.extend((0, j) for j in range(6 * i + 1, hi))
            assert all(abs(x - y) + abs(a - b) == 1 for (x, a), (y, b) in zip(path, path[1:]))
            assert len(set(path)) == len(path)
            assert not set(targets).intersection(path)
            used += 1
    return used


def add(g, a, b):
    g[a].add(b)
    g[b].add(a)


def paths(g, a, b):
    work = [(a,)]
    while work:
        p = work.pop()
        if p[-1] == b:
            yield p
        else:
            work.extend(p + (x,) for x in g[p[-1]] if x not in p)


def segments(g, terminals):
    touched = set(terminals)
    proper = set(terminals)
    for x, y in combinations(terminals, 2):
        for p in paths(g, x, y):
            touched |= set(p)
            if not terminals.intersection(p[1:-1]):
                proper |= set(p)
    assert touched == proper
    unseen = set(g) - touched
    while unseen:
        v = unseen.pop()
        block = {v}
        todo = [v]
        while todo:
            nxt = g[todo.pop()] & unseen
            unseen -= nxt
            block |= nxt
            todo += list(nxt)
        assert len(set.union(*(g[w] for w in block)) & touched) <= 1


def test_joints():
    count = 0
    for n in range(3, 6):
        all_edges = list(combinations(range(n), 2))
        for mask in range(1 << len(all_edges)):
            g = {x: set() for x in range(n)}
            for i, (x, y) in enumerate(all_edges):
                if (mask >> i) & 1:
                    add(g, x, y)
            for terminal_mask in range(1, 1 << n):
                t = {x for x in g if terminal_mask >> x & 1}
                segments(g, t)
                count += 1
    return count


def test_colors():
    # Each eligible tip pair is covered by at least one quarter of the colorings.
    pairs = 0
    for n in range(1, 8):
        positions = [32 * i for i in range(n)]
        for x in positions:
            for y in range(-1, 32 * n, 3):
                if abs(x - y) < 5:
                    continue
                tight = [i for i, t in enumerate(positions) if abs(t - y) < 5]
                inc = sum(
                    int(mask >> positions.index(x) & 1) * int(all(not mask >> i & 1 for i in tight))
                    for mask in range(1 << n)
                )
                assert 4 * inc >= 1 << n
                pairs += 1
    return pairs


def test_local_weave():
    for _ in range(500):
        slots = RNG.randint(1, 20)
        path = []
        last, side = -1, 0
        for k in range(slots):
            a, b = RNG.randrange(2), RNG.randrange(2)
            i = 32 * k + RNG.randint(0, 5)
            j = i + RNG.randint(0 if a != b else 1, 6)
            if not path:
                side = a
            if side != a:
                path += [(side, last + 1), (a, last + 1)]
                last += 1
                side = a
            path.extend((side, t) for t in range(last + 1, i + 1))
            path.extend((2 + k, t) for t in range(RNG.randint(1, 99)))
            path.append((b, j))
            last, side = j, b
        assert len(set(path)) == len(path)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("two-axis permutations", test_rectangles())
    print("colored zone walks", test_zone_path())
    print("proper local ears and single-joint checks", test_joints())
    print("far ordered pairs checked over all colorings", test_colors())
    test_local_weave()
    print("localized long-ear weaves 500")
    print("OK")
