"""Local price and topology checks for a seam-identification donor."""

from collections import Counter
from itertools import combinations, product


def adjacent(a, b):
    return (a - b) % 5 in (1, 4)


def arcs(a, b):
    delta = (a - b) % 5
    return delta, 5 - delta


def pairable(marks):
    # There are three groups. Every marked contact must be retained,
    # every group is nonempty, and any doubled group uses adjacent T sockets.
    sites = range(5)
    positions = [x for x in sites if marks[x] != "."]
    for colors in product(range(3), repeat=len(positions)):
        groups = [[x for x, k in zip(positions, colors) if k == j] for j in range(3)]
        if all(
            len(g) == 1
            or (len(g) == 2 and all(marks[x] == "T" for x in g) and adjacent(*g))
            for g in groups
        ):
            return groups
    return None


def local_deficits():
    tests = Counter()
    for d, kind, w in product((0, 1, 2), ("adjacent", "diagonal"), (1, 2)):
        if d == 2 and kind == "diagonal" and w == 1:
            continue
        dist = 1 if kind == "adjacent" else 2
        vals = sorted(2 * w + 1 - d - y for y in (dist, 5 - dist))
        low, high = vals
        assert low <= 2 - d and high >= 0 and high - low in (1, 3)
        if low < 0:
            assert 0 <= high <= 2
        tests[d] += 1
    for x, y in combinations(range(5), 2):
        if not adjacent(x, y):
            continue
        remaining = sorted(set(range(5)) - {x, y})
        for a, b in combinations(remaining, 2):
            dist = min(arcs(a, b))
            for d in (0, 1, 2):
                if d == 2 and dist == 2:
                    continue
                assert 0 <= 3 - dist - d <= 4 - d
                tests["two visits"] += 1
    print("Local deficits", tests)


def layouts():
    stats = Counter()
    for d in range(5):
        for direct in combinations(range(5), d):
            choices = (
                (0, 1) if d in (1, 2) else (0,) if d == 0 else (1,) if d == 3 else (2,)
            )
            for keep in choices:
                for kept in combinations(direct, keep):
                    marks = [
                        "D" if x in kept else "." if x in direct else "T"
                        for x in range(5)
                    ]
                    groups = pairable(marks)
                    assert groups is not None
                    if keep == 2:
                        assert d == 4 and sum(len(g) for g in groups) == 3
                    stats[d, keep] += 1
    print("Layouts by direct and retained counts", sorted(stats.items()))


def sums(bounds):
    out = {0}
    for a in bounds:
        out = {x + y for x in out for y in a}
    return out


def check_rings():
    for j in range(2, 9):
        n = 1 << j
        for q in range(n + 1):
            lo = 2 * n + q
            hi = 5 * n - q
            assert lo <= 4 * n <= hi
            if q == 1:
                assert (4 * n - lo) % 3 in (0, 1)
    for q in range(2, 10):
        for b in range(12):
            assert 0 in sums([(0, 1)] * q + [(-1, 2)] * b)
    print("Direct ring and double-transfer checks passed")


if __name__ == "__main__":
    assert __debug__
    local_deficits()
    layouts()
    check_rings()
