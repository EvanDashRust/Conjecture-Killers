"""Geometry checks for indispensable_strip.md, independent of the upper scale."""

from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random

RNG = Random(640776)


def connected(n, edges, deleted=()):
    remaining = set(range(n)) - set(deleted)
    seen = {min(remaining)}
    while True:
        extended = seen | {
            y for edge in edges if seen.intersection(edge) for y in edge if y in remaining
        }
        if seen == extended:
            return seen == remaining
        seen = extended


def paths(n, edges, source, target):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    work = [(source,)]
    while work:
        p = work.pop()
        if p[-1] == target:
            yield p
            continue
        for y in adj[p[-1]] - set(p):
            work.append(p + (y,))


def used(path):
    return {tuple(sorted((x, y))) for x, y in zip(path, path[1:])}


def check_cap(n, full, stats):
    degrees = Counter(x for edge in full for x in edge)
    if any(degrees[x] < 3 for x in range(n)):
        return
    if not all(connected(n, full, pair) for pair in combinations(range(n), 2)):
        return
    for marked in ((0, 2), (2, 3)):
        marks = {(0, 1), marked}
        if not marks <= full:
            continue
        w = full - marks
        if marked[0] == 0:
            # Shared tip zero is stationary, so use the other strand.
            real = {e for e in w if 0 not in e}
            choices = list(paths(n, real, 1, 2))
            assert set.union(*(used(p) for p in choices)) == real
            stats["stationary"] += 1
        else:
            # Enumerate paths closing at (0,1) and traversing (2,3).
            choices = [p for p in paths(n, full - {(0, 1)}, 0, 1) if marked in used(p)]
            visited = set.union(*(used(p) for p in choices)) - marks
            for e in w - visited:
                assert not connected(n, w - {e})
                stats["unused bridges"] += 1
            stats["moving"] += 1
            if any(
                len(p) in (4, 8) for e in w for p in paths(n, w - {e}, *e)
            ):
                continue
            lengths = {len(p) for p in choices}
            assert gcd(*(x - min(lengths) for x in lengths)) in (1, 2)
            assert any(x + 1 in lengths or x + 2 in lengths for x in lengths)
            stats["bare step"] += 1


def scan_caps():
    stats = Counter()
    for n in range(4, 7):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            if mask.bit_count() * 2 < 3 * n:
                continue
            full = {e for i, e in enumerate(edges) if mask >> i & 1}
            check_cap(n, full, stats)
    for _ in range(1000):
        n = RNG.randint(7, 9)
        full = {e for e in combinations(range(n), 2) if RNG.random() < 0.42}
        full |= {(0, 1), (2, 3), (0, 2)}
        check_cap(n, full, stats)
    return dict(sorted(stats.items()))


def flat():
    total = valid = best = 0
    for n in range(2, 10):
        for moves in product((0, 1), repeat=n):
            x = y = 0
            states = [(x, y)]
            for i in moves:
                x += i
                y += 1 - i
                states.append((x, y))
            if not x or not y:
                continue
            for mask in range(1 << (n + 1)):
                total += 1
                if mask & (mask >> 2):
                    continue
                regs = [state for i, state in enumerate(states) if mask >> i & 1]
                if set(range(1, x)) - {u for u, _ in regs}:
                    continue
                if set(range(1, y)) - {v for _, v in regs}:
                    continue
                valid += 1
                best = max(best, n)
                assert n <= 5
    return total, valid, best


def triple():
    for _ in range(5000):
        n = RNG.randrange(4, 30)
        vals = {}
        for side in (0, 1):
            for i in range(n):
                vals[frozenset(((side, i), (side, i + 1)))] = RNG.randrange(1, 1000)
        for i in range(1, n):
            vals[frozenset(((0, i), (1, i)))] = RNG.randrange(1, 1000)
        x, y, z = sorted(RNG.sample(range(1, n), 3))

        def passage(switches):
            side = 1
            route = [(1, 0)]
            for j in range(1, n + 1):
                route.append((side, j))
                if j in switches:
                    side ^= 1
                    route.append((side, j))
            assert len(route) == len(set(route))
            assert route[-1] == (0, n)
            assert (0, 0) not in route and (1, n) not in route
            return sum(vals[frozenset(e)] for e in zip(route, route[1:]))

        assert passage([x, y, z]) + passage([y]) - passage([x]) - passage([z]) == (
            2 * vals[frozenset(((0, y), (1, y)))]
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("capped graph controls", scan_caps())
    print("flat state masks (all, valid, maximum steps)", flat())
    triple()
    print("actual opposite-rail choices 5000")
    print("OK")
