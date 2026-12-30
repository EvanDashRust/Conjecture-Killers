"""Finite arithmetic checks for ancestral_signatures and unmerged_t3_count.
No graph realization, external theorem, or asymptotic bound is certified.
"""
from itertools import combinations, permutations, product


def check_tripods():
    checked = 0
    for h, x, y in combinations(range(18), 3):
        for a, b in product(range(1, 5), repeat=2):
            for power, e in product((1, 2, 4, 8), range(3)):
                c = power + e
                hx = x - h - a - c
                hy = y - h - b - c
                xy = y - x - a - b
                assert hx + hy - xy == 2 * (x - h - c)
                if min(hx, hy, xy) >= 0:
                    assert max(hx, hy, xy) > 0
                checked += 1
    return checked


def reversal(a, b, c, d, p, q):
    assert a < b < c < d
    individual = c - a - p + d - b - q
    double = d - a - p - (c - b) - q
    assert individual - double == 2 * (c - b)
    return individual - double


def check_inside():
    # Distinct fresh right partners y, disjoint label set h. Include first,
    # last and intervening ties on labels, even when a left or right extreme.
    checked = 0
    for ys in permutations(range(6, 13), 4):
        labels = sorted(set(range(6, 13)) - set(ys))
        for hs in product(labels, repeat=4):
            selected, exceptions, u = [], [], None
            for x, (y, h) in enumerate(zip(ys, hs)):
                low, high = sorted((h, y))
                if u is not None and high > u:
                    exceptions.append(reversal(j, x, u, high, j + 1, x + 1))
                else:
                    selected.append((low, high, h))
                if u is None or low < u:
                    u, j = low, x
            assert all(s > t for s, t in zip(exceptions, exceptions[1:]))
            assert all(a[0] >= b[1] for a, b in zip(selected, selected[1:]))
            assert all(sum(h == row[2] for row in selected) <= 2 for h in labels)
            checked += 1
    return checked


def check_outside():
    checked = 0
    for hs in product(range(5), repeat=6):
        xs = range(13, 7, -1)
        selected, exceptions, u = [], [], None
        for x, h in zip(xs, hs):
            if u is not None and h < u:
                exceptions.append(reversal(h, u, x, j, 4, 1))
            else:
                selected.append((x, h))
            if u is None or h > u:
                u, j = h, x
        assert all(s > t for s, t in zip(exceptions, exceptions[1:]))
        for price in (1, 3, 8, 17):
            signatures = [2 * (x - h - price) for x, h in selected]
            assert all(s > t for s, t in zip(signatures, signatures[1:]))
        checked += 1
    return checked


def check_spacing():
    checked = 0
    for D in range(1, 11):
        for count in range(1, 1000):
            spans = range(2 * count + 6 * D, 6 * D, -2)
            kept = spans[::20 * D]
            assert len(kept) == (count + 20 * D - 1) // (20 * D)
            assert all(2 * a - 18 * D > 2 * b + 6 * D
                       for a, b in zip(kept, kept[1:]))
            checked += 1
        for offsets in product(range(1, 2 * D + 1), repeat=3):
            b = 7 * D
            R = set(offsets) | {6 * D}
            K = {b - t for t in R}
            lhs = {2 * b - i - j - k + h for i, j, k, h in product(R, repeat=4)}
            rhs = {i + j + k - h for i, j, k, h in product(K, repeat=4)}
            assert lhs == rhs
            assert min(lhs) >= 2 * b - 18 * D
            assert max(lhs) <= 2 * b + 6 * D
            checked += 1
    return checked


if __name__ == "__main__":
    for test in (check_tripods, check_inside, check_outside, check_spacing):
        print(test.__name__, test())
