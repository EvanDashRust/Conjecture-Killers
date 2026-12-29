"""Small graph controls for pairing the two six-even profiles."""

from collections import Counter
from itertools import combinations, product


def pairs(n):
    return list(combinations(range(n), 2))


def square_free(n, edges):
    nbr = [0] * n
    for a, b in edges:
        nbr[a] |= 1 << b
        nbr[b] |= 1 << a
    return all((nbr[a] & nbr[b]).bit_count() <= 1 for a, b in combinations(range(n), 2))


def labels():
    E = pairs(6)
    assert not any(square_free(6, g) for g in combinations(E, 8))
    print(
        "Seven-edge square-free supports",
        sum(square_free(6, g) for g in combinations(E, 7)),
    )
    tri = [set(combinations(t, 2)) for t in combinations(range(6), 3)]
    attempts = 0
    for x, y in combinations(tri, 2):
        if not x & y:
            for g in combinations(set(E) - x - y, 5):
                attempts += 1
                assert any(not square_free(6, (*g, u, v)) for u, v in product(x, y))
    print("Two triangle configurations ruled out", attempts)


def all_one(n, edges):
    seen = {next(iter(edges))[0]}
    changed = True
    while changed:
        changed = False
        for a, b in edges:
            if (a in seen) != (b in seen):
                seen.add(a)
                seen.add(b)
                changed = True
    return all(i in seen for e in edges for i in e)


def comps():
    for n in (6, 7):
        m = 2 * n - 5
        total = 0
        good = 0
        for g in combinations(pairs(n), m):
            d = Counter(v for e in g for v in e)
            if len(d) != n or min(d.values()) < 2 or max(d.values()) > 3:
                continue
            if not all_one(n, g) or not square_free(n, g):
                continue
            total += 1
            occurrences = 0
            for tri in combinations(range(n), 3):
                edges = set(combinations(tri, 2))
                if edges <= set(g):
                    assert all_one(n, set(g) - edges)
                    occurrences += 1
            assert occurrences
            good += occurrences
        print("Component order", n, "labeled systems", total, "free triangles", good)


def charges():
    for n, m in [(n, 27) for n in range(37, 42)] + [(n, 29) for n in range(39, 41)]:
        bill = 2 * (n - 6) - m
        possible = []
        for odd in range(m % 2, m + 1, 2):
            if m - odd > 14 or 3 * odd > bill:
                continue
            for tri in range(2):
                for r in range(odd - tri + 1):
                    if 2 * r > bill - 3 * odd:
                        continue
                    if m - odd <= 2 * tri + 2 * r + (bill - 3 * odd) + 4:
                        possible.append((odd, tri, r))
        assert possible == ([(13, 1, 2)] if n == 41 else [])
        print("Profile", n, m, "at most one triangle component", possible)


if __name__ == "__main__":
    assert __debug__
    labels()
    comps()
    charges()
