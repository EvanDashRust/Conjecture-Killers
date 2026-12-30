"""All local loss patterns for five_socket_orientation.md.
Also verify the signed contact menus in pentagon_supplies.md.
Run with assertions, Python 3.10+.
"""

from collections import Counter
from itertools import combinations, pairwise, permutations

FIVE = set(range(5))


def adj(x, y):
    return (x - y) % 5 in (1, 4)


def good(S):
    return len(S) in (2, 3) and any(adj(x, y) for x, y in combinations(S, 2))


def correct(seed, initial, old, new, depth, counts):
    if not old:
        return
    for loss in old:
        remaining = old - {loss}
        current = remaining | new
        free = FIVE - initial - new
        counts[(seed, len(initial), depth)] += 1
        if seed:
            assert good(current)
            continue
        if len(initial) == 3 and good(current):
            continue
        if len(initial) == 3:
            choices = {i for i in free if all(adj(i, v) for v in current)}
            if not choices:
                choices = free
        else:
            assert len(current) == 1
            v = next(iter(current))
            choices = {i for i in free if adj(i, v)}
            if depth == 1 and not good(initial):
                choices = {i for i in choices if not adj(i, loss)}
        assert choices
        for i in choices:
            assert good(current | {i})
            correct(False, initial, remaining, new | {i}, depth + 1, counts)


def orientation():
    counts = Counter()
    for k in (2, 3):
        for row in combinations(FIVE, k):
            I = set(row)
            correct(False, I, I, set(), 1, counts)
            if not good(I):
                middle = {j for j in FIVE - I if all(adj(i, j) for i in I)}
                assert len(middle) == 1
                correct(True, I, I, middle, 1, counts)
    print(
        "local loss states (seed,initial indegree,visit) and counts",
        sorted(counts.items()),
    )


def physical_paths(i, j):
    for sign in (-1, 1):
        l = (sign * (j - i)) % 5
        yield l + 1, {(i + sign * a) % 5 for a in range(l + 1)}


def logical_paths(kind, i, j):
    positions = {
        "path": {0: 1, 1: 0, 2: 0, 3: 2, 4: 2},
        "edge": {1: 0, 2: 0, 3: 1, 4: 1},
        "tri": {0: 0, 1: 1, 2: 2},
    }
    a, b = positions[kind][i], positions[kind][j]
    yield set(range(min(a, b), max(a, b) + 1))
    if kind == "tri":
        # direct edge between 0 and 2 is the additional alternative
        yield {a, b} if abs(a - b) == 2 else {0, 1, 2}


def menus():
    counts = Counter()
    seen = set()

    def check(kind, q, W, prices, visits):
        ds = tuple(sorted({p - 2 * q for p in prices}))
        assert ds[0] <= 0 and ds[-1] >= -W, (kind, q, W, ds)
        assert all(b - a <= 3 for a, b in pairwise(ds))
        seen.add((kind, q, W, ds))
        counts[(kind, visits)] += 1

    for kind, sign in (
        ("path", {0: -1, 1: 1, 2: 1, 3: 1, 4: 1}),
        ("edge", {1: -1, 2: -1, 3: 1, 4: 1}),
        ("edge", {1: 1, 2: 1, 3: -1, 4: -1}),
    ):
        for i, j in combinations(sign, 2):
            for A in logical_paths(kind, i, j):
                check(
                    kind,
                    len(A),
                    sign[i] + sign[j],
                    [p for p, _ in physical_paths(i, j)],
                    1,
                )
                for k, l in combinations(set(sign) - {i, j}, 2):
                    for B in logical_paths(kind, k, l):
                        if A & B:
                            continue
                        prices = [
                            p + q
                            for p, x in physical_paths(i, j)
                            for q, y in physical_paths(k, l)
                            if not x & y
                        ]
                        check(
                            kind,
                            len(A | B),
                            sum(sign[z] for z in (i, j, k, l)),
                            prices,
                            2,
                        )
    for row in permutations(FIVE, 3):
        for i, j in combinations(range(3), 2):
            for A in logical_paths("tri", i, j):
                check(
                    "tri", len(A), 2, [p for p, _ in physical_paths(row[i], row[j])], 1
                )
    print("local passage checks (piece,visits)", sorted(counts.items()))
    print("distinct (piece,q,w,menu)", len(seen))


if __name__ == "__main__":
    orientation()
    menus()
