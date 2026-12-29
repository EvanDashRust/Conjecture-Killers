"""Finite displaced-anchor controls for three_label_signed.md."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from random import Random


def selections(windows):
    # Maximal reach among intervals starting before the current right end.
    # Remove every interval contained in its two neighbors.
    kept = []
    for w in sorted(windows, key=lambda t: (t[0], -t[1])):
        if kept and kept[-1][1] >= w[1]:
            continue
        while len(kept) > 1 and kept[-2][1] > w[0]:
            kept.pop()
        kept.append(w)
    return kept


def check_lists(data, stats):
    x, a, b = zip(*data)
    n = len(x)
    windows = []
    first = set()
    for i in range(n):
        r = max(x[k] for k in range(n) if b[i] == b[k])
        if r < a[i]:
            windows.append((r, a[i], i))
        for j in range(i + 1, n):
            if x[j] < a[i] and b[j] < b[i]:
                first.add(j)
    keep = selections(windows)
    got = set()
    for color in (0, 1):
        end = 0
        limits = []
        for l, r, i in keep[color::2]:
            assert l >= end
            end = r
            js = [j for j in range(n) if l < x[j] < r]
            got.update(js)
            if js:
                stats["peak window count"] = max(
                    stats["peak window count"], len(limits) + 1
                )
                if limits:
                    assert limits[-1][0] > b[i] - x[js[0]]
                limits.append((b[js[-1]] - a[i], b[i] - x[js[0]]))
                assert all(b[j] < b[i] and x[i] < x[j] < a[i] for j in js)
    assert got == first
    stats["right invasions"] += len(first)
    second = set()
    last = -1
    for j in range(n):
        valid = [i for i in range(j + 1, n) if a[i] < x[j] and b[i] < b[j]]
        if valid:
            assert max(valid) >= last
            last = max(valid)
            second.add(j)
    stats["left invasions"] += len(second)
    groups = []
    for j in range(n):
        if j in first or j in second:
            continue
        if not groups or b[groups[-1][-1]] != b[j]:
            groups.append([])
        if len(groups) >= 3:
            assert all(a[i] <= a[j] for group in groups[:-2] for i in group)
        groups[-1].append(j)
    stats["lists"] += 1


def order_checks():
    stats = Counter()
    for a in product(range(1, 7), repeat=4):
        for b in combinations_with_replacement(range(7, 11), 4):
            check_lists(list(zip((1, 2, 4, 6), a, reversed(b))), stats)
    rng = Random(17138)
    for _ in range(25000):
        n = rng.randrange(5, 61)
        data = []
        for x in range(1, n + 1):
            adj = rng.randrange(-6, 7)
            a = min(n, max(1, x + adj))
            b = n + 1 + (n - x) // 2
            data.append((x, a, b))
        check_lists(data, stats)
    print("Order controls", dict(stats))


def signature_checks():
    stats = Counter()
    for x, w, a, z, b in combinations(range(18), 5):
        for power in (2, 4, 8, 16):
            if power >= b - a:
                continue
            for A in range(1, power):
                B = power - A
                for C in range(1, min(a - x - A, b - x - B) + 1):
                    for t in (1, 2, 3, 4, 5):
                        if t > z - w:
                            continue
                        h = w - x + z - a - C - A - t
                        h2 = a - w + b - z - power - t
                        if min(h, h2) < 0:
                            continue
                        s1 = b - x - C - B
                        s2 = b - a - power
                        s3 = z - w - t
                        sig = s1 + s2 + s3 - h
                        assert sig == 2 * (b - w - B)
                        assert 2 * (z - a) <= sig <= 2 * (b - w)
                        stats["scores"] += 1
                        stats["zero reversal"] += min(h, h2) == 0
    print("Tripod plus crossing arm", dict(stats))


if __name__ == "__main__":
    order_checks()
    signature_checks()
