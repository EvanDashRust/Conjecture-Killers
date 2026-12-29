"""Finite wiring controls for ordinary_cut.md, independent of degree hypotheses."""

from collections import Counter
from itertools import combinations, pairwise
from random import Random


def chain(a, b):
    return list(range(a, b + 1))


def simple(p, m, stars):
    assert len(set(p)) == len(p)
    for a, b in pairwise(p):
        if a <= m and b <= m:
            assert abs(a - b) == 1
        else:
            assert min(a, b) <= m and min(a, b) in stars[max(a, b)]


def test(m, records, y, stats):
    stars = {m + 1 + i: A for i, A in enumerate(records)}
    stats["tested"] += 1
    bypass = [
        (a, z, h) for h, A in stars.items() for a in A if a < y for z in A if z > y
    ]
    if not bypass:
        return
    stats["bypasses"] += 1
    a, z, start = max(bypass)
    d = [0, a]
    P = [0]
    Q = chain(z, m)[::-1] + [start, a]
    latest = start
    if a:
        while True:
            j = len(d) - 1
            stats["segments"] += 1
            assert (P[-1], Q[-1]) == tuple(d[-2:])
            seg = chain(*d[-2:])
            route = P[:-1] + seg + Q[::-1][1:]
            simple(route, m, stars)
            assert y not in route
            assert {route[0], route[-1]} == {0, m}
            free = [
                (x, h)
                for h, A in stars.items()
                if y in A and max(A) == y and h != latest
                for x in A
                if d[-2] < x < d[-1]
            ]
            for (x, h), (w, k) in combinations(sorted(free), 2):
                if x == w or h == k:
                    continue
                assert h not in route and k not in route
                alt = route[: route.index(x) + 1] + [h, y, k] + route[route.index(w) :]
                simple(alt, m, stars)
                assert (y - x - 2) + (y - w - 2) + len(alt) - len(route) == 2 * (y - w)
                stats["signature routes"] += 1
            advance = [
                (v, u, h)
                for h, A in stars.items()
                for u in A
                if u < d[-1]
                for v in A
                if d[-1] < v < y
            ]
            if not advance:
                break
            v, u, h = max(advance)
            assert u >= d[-2] and h not in route
            P, Q = Q, P + chain(d[-2] + 1, u) + [h, v]
            d.append(v)
            latest = h
    stats["max steps"] = max(stats["max steps"], len(d) - 2)
    for h, A in stars.items():
        if any(d[-1] < x < y for x in A):
            assert min(A) >= d[-1] and max(A) <= y
            stats["closed chamber incidences"] += 1
        if y not in A or max(A) > y:
            continue
        active = []
        for j, (a, b) in enumerate(pairwise(d)):
            if any(a < x <= b for x in A):
                stats["windows"] += 1
                active.append(j)
                lo = d[j - 1] if j else 0
                hi = d[j + 3] if j + 3 < len(d) else y
                assert all(lo <= w <= hi for w in A if w < y)
        assert len(active) <= 3
        if active:
            assert max(active) - min(active) <= 2


def main():
    m = 5
    templates = [x for k in (2, 3) for x in combinations(range(m + 1), k)]
    stats = Counter()
    for records in combinations(templates, 4):
        for y in range(1, m):
            test(m, records, y, stats)
    print("Four distinct two- or three-feet stars, P=5", dict(stats))
    rng = Random(809603)
    stats = Counter()
    for _ in range(9000):
        m = rng.randrange(10, 81)
        y = rng.randrange(5, m)
        records = []
        for _ in range(rng.randrange(4, 26)):
            k = rng.randrange(2, 5)
            x = rng.randrange(1, y - 1)
            records.append(
                tuple(sorted(rng.sample(range(y), k - 1) + [y]))
                if x % 3
                else (x - 1, x + 1)
            )
        if rng.randrange(2):
            a = rng.randrange(1, y)
            records.append((a, m))
            records.extend((k - 1, k + 1) for k in range(a, y - 1))
        else:
            records.extend(
                tuple(sorted(rng.sample(range(m + 1), rng.randrange(2, 5))))
                for _ in range(3)
            )
        test(m, records, y, stats)
    print("Seeded stars, P=10..80", dict(stats))


if __name__ == "__main__":
    main()
