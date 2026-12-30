"""Finite local checks for exact_decorations.md. No proof by enumeration."""
from itertools import combinations, product
from random import Random


def reduce_turns(intervals, H):
    # Delete consecutive pairs of turns whose combined contribution is
    # zero modulo H. Retain the one final odd turn if present.
    pairs = list(zip(intervals[0::2], intervals[1::2]))
    while len(pairs) >= H:
        at = {0: 0}
        value = 0
        for j, ((_, high), (low, _)) in enumerate(pairs, 1):
            value = (value + 2 * (high - low)) % H
            if value in at:
                del pairs[at[value]:j]
                break
            at[value] = j
        else:
            raise AssertionError("no removable block")
    return [arm for p in pairs for arm in p] + (
        list(intervals[-1:]) if len(intervals) % 2 else [])


def prefix(intervals, b, D):
    # A line plus private length-exact ears. Verify the actual trace on
    # the line, not just the expression for its length.
    here = 0
    visited = {0}
    length, sign = 0, 1
    for x, y in intervals:
        assert 0 < x < b < y < D
        near, far = (x, y) if sign > 0 else (y, x)
        assert (near - here) * sign >= 0
        for z in range(here + sign, near + sign, sign):
            assert z not in visited
            visited.add(z)
        assert far not in visited
        visited.add(far)
        length += abs(near - here) + y - x
        here, sign = far, -sign
    for z in range(here + sign, b + sign, sign):
        assert z not in visited
        visited.add(z)
    length += abs(b - here)
    assert D not in visited
    expected = b + 2 * sum(hi - lo for (_, hi), (lo, _) in
                            zip(intervals[0::2], intervals[1::2]))
    if len(intervals) % 2:
        expected += 2 * (intervals[-1][1] - b)
    assert expected == length
    return length


def check_prefixes():
    cnt = 0
    for D in range(2, 17):
        for b in range(1, D):
            for k in range(min(b, D - b)):
                for lefts in combinations(range(1, b), k):
                    for rights in combinations(range(b + 1, D), k):
                        turns = list(zip(lefts, reversed(rights)))
                        length = prefix(turns, b, D)
                        for H in range(1, 6):
                            reduced = reduce_turns(turns, H)
                            smaller = prefix(reduced, b, D)
                            assert smaller <= length
                            assert smaller <= (2 * H + 1) * D
                            assert (length - smaller) % H == 0
                            cnt += 1
    return cnt


def check_placements():
    count = 0
    for i, j in combinations(range(20), 2):
        for a, b in product((1, 2, 4, 8), repeat=2):
            C = 64
            left = {i + a, i - a + C}
            right = {j + b, j - b + C}
            assert len(left | right) >= 3
            if left & right:
                assert j - i + a + b in (2 * max(a, b), C)
            count += 1
    return count


def check_gains():
    # Tied lower-bound residues require dropping couples. Verify the
    # full progression by treating each selected item as an independent
    # positional gain. Numerical coincidences are allowed in this check.
    rng = Random(12371)
    cnt = 0
    for h in range(1, 9):
        for _ in range(50):
            pairs = []
            for width in ([h] * (100 + h*h) +
                          [h*rng.randint(1, 100) for j in range(50)]):
                lo = rng.randint(1, 1000)
                pairs.append((lo, lo + width))
            keep = [False] * len(pairs)
            for r in range(h):
                members = [i for i, (a, _) in enumerate(pairs) if a % h == r]
                for i in members[:len(members) - len(members) % h]:
                    keep[i] = True
            assert sum(keep[:100+h*h]) >= 100
            lo, hi, mask = 0, 0, 1
            for ok, (a, b) in zip(keep, pairs):
                if ok:
                    lo, hi = lo + a, hi + b
                    mask = (mask << a) | (mask << b)
            assert lo % h == 0 and hi % h == 0
            target = ((1 << (hi-lo+h)) - 1) // ((1 << h) - 1)
            assert mask == target << lo
            cnt += 1
    return cnt


if __name__ == "__main__":
    for test in (check_prefixes, check_placements, check_gains):
        print(test.__name__, test())
