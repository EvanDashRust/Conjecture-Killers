"""Finite checks of the shortcut optimizations and two-step arithmetic."""
from fractions import Fraction
from itertools import combinations
from math import log2
import random


def optimum(records):
    """Maximum length of disjoint closed intervals with distinct resources."""
    records = sorted(records)
    ans = (0, [])

    def visit(pos, stop, used, total, keep):
        nonlocal ans
        if total > ans[0]:
            ans = (total, keep)
        for j in range(pos, len(records)):
            a, b, tag = records[j]
            if a > stop and tag not in used:
                visit(j + 1, b, used | {tag}, total + b - a, keep + [records[j]])

    visit(0, -1, set(), 0, [])
    return ans


def geometric_checks(rng):
    count, exchanged, occupied = 0, 0, 0
    for _ in range(3000):
        w = rng.randint(30, 180)
        tags = range(1, rng.randint(4, 9))
        records = set()
        for _ in range(rng.randint(4, 18)):
            a, b = sorted(rng.sample(range(w + 1), 2))
            records.add((a, b, rng.choice(tags)))
        val, chosen = optimum(records)
        assert sum(b - a for a, b, y in chosen) == val
        lens = {y: b - a for a, b, y in chosen}
        for a, b, y in records:
            d = b - a
            coverage = sum(max(0, min(b, q) - max(a, p)) for p, q, _ in chosen)
            u = d - coverage
            extras = sum(q - p for p, q, _ in chosen if p <= a <= q or p <= b <= q)
            assert u <= lens.get(y, 0) + extras
            if u >= d / 4 and extras < d / 8:
                assert lens[y] >= d / 8
                exchanged += 1
            count += 1
            # A gap containing the hub and wholly within the direct interval.
            if d >= 4:
                left = rng.randrange(a + 1, b)
                hub = (left + b) / 2
                for p, q, _ in chosen:
                    # Only records whose endpoint is a nearest contact are eligible.
                    if not p <= b <= q or left < p < b:
                        continue
                    if not p <= hub <= q:
                        assert p == b
                        assert hub < p
                    occupied += 1
    return count, exchanged, occupied


def entropy_checks(rng):
    tests, total = 0, 0

    def split(items, min_d, seen):
        d = items[-1] - items[0]
        if d <= 2 * min_d:
            assert len(items) <= 2 * min_d + 1
            return
        buckets = [[] for _ in range(8)]
        for x in items:
            length = max(x - items[0], items[-1] - x)
            r = 1 << (length.bit_length() - 1)
            assert length >= min_d and r not in seen[x]
            seen[x].add(r)
            buckets[min(7, 8 * (x - items[0]) // d)].append(x)
        for b in buckets:
            if b:
                assert 8 * (b[-1] - b[0]) <= d
                split(b, min_d, seen)

    for _ in range(3000):
        n = rng.randint(1, 200)
        minimum = rng.randint(1, 50)
        xs = sorted(rng.sample(range(10 * n), n))
        seen = {x: set() for x in xs}
        split(xs, minimum, seen)
        witness_count = sum(map(len, seen.values()))
        assert witness_count + 1e-9 >= n * log2(n / (2 * minimum + 1)) / 3
        total += witness_count
        tests += 1
    return tests, total


def dyadic_crossing_checks(rng):
    tests = 0
    for _ in range(5000):
        # Work in fractions of the parent width so very large cases cost no more.
        A = rng.randint(1, 80)
        epsilon = Fraction(1, 1000 * A)
        target = Fraction(rng.randint(334, 666), 1000)
        center = target - rng.randint(0, 2) * epsilon
        retained = center - 2 * epsilon
        assert retained > Fraction(1, 4)
        assert center + retained / A > target
        assert Fraction(1, 4) + 3 * epsilon < target
        tests += 1
    return tests


if __name__ == "__main__":
    r = random.Random(126499)
    print("intervals, short-end exchanges, hub-gap placements", geometric_checks(r))
    print("entropy samples and distinct assigned scales", entropy_checks(r))
    print("crossing margin samples", dyadic_crossing_checks(r))
    print("finite checks only; no limit theorem or physical graph is certified")
