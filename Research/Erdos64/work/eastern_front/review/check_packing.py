"""Finite stress tests for the one-contact lemma and the remainder accounting.

Run with Python 3.10+ using `python3 check_packing.py`.
Indices are zero-based. No packages, input files, or randomness are used.
The proof for arbitrary lengths is in AliceAudit.md.
"""

from collections import Counter
from itertools import combinations, product


LIMIT = 180


def blocks(start, count):
    return [(x, x + 1, x + 2) for x in range(start, start + 3 * count, 3)]


def protect_path(s, i):
    k, r = divmod(s, 3)
    if r == 1:
        if i % 3 == 0:
            return blocks(0, i // 3) + blocks(i + 1, k - i // 3)
        return blocks((i - 1) % 3, k)
    if r == 2:
        return blocks((i - 1) % 3, k)
    raise ValueError("positive remainder required")


def protect_cycle(s, i):
    return [tuple(x % s for x in tri) for tri in blocks(i + 1, s // 3)]


def check(s, packing, cycle=False):
    assert len(packing) == s // 3
    covered = set()
    ends = set()
    for a, b, c in packing:
        assert 0 <= min(a, b, c) <= max(a, b, c) < s
        if cycle:
            assert (b - a) % s == (c - b) % s == 1
        else:
            assert b - a == c - b == 1
        covered.update([a, b, c])
        ends.update([a, c])
    assert len(covered) == 3 * len(packing)
    return covered, ends


def optimum(s, banned_ends):
    # Last vertex either stays uncovered or ends the last triple.
    table = [0] * (s + 1)
    for i in range(3, s + 1):
        table[i] = table[i - 1]
        if i - 3 not in banned_ends and i - 1 not in banned_ends:
            table[i] = max(table[i], table[i - 3] + 1)
    return table[-1]


def main():
    counts = Counter()
    for s in range(1, LIMIT + 1):
        if s % 3 == 0:
            continue
        for i in range(s):
            _, ends = check(s, protect_path(s, i))
            assert i not in ends
            assert optimum(s, {i}) == s // 3
            counts["path contact"] += 1
            if s >= 3:
                used, _ = check(s, protect_cycle(s, i), cycle=True)
                assert i not in used
                counts["cycle contact"] += 1

        for chosen, offset in [(0, s % 3), (s - 1, 0)]:
            covered, _ = check(s, blocks(offset, s // 3))
            assert chosen not in covered
            counts["reserved path endpoint"] += 1

    # Local capacities, including a vertex with no assignments.
    for load in range(4):
        for rem in product((1, 2), repeat=load):
            assert sum(rem) <= 3 + 3 * int(load >= 2)
            counts["remainder vector"] += 1

    # Every host vertex of original degree d>=4 assigned m components
    # has m(d-2)<=d. The analytic argument treats all d.
    for d in range(4, 101):
        for m in range(d + 1):
            if m * (d - 2) <= d:
                assert m < 2 or (d, m) == (4, 2)
                counts["feasible witness count"] += 1

    # The C11 side lemma of the previous 19/10 argument.
    orbit = [
        {(sign * x + t) % 11 for x in (0, 1, 4, 8)}
        for sign in (-1, 1)
        for t in range(11)
    ]
    for state in product((False, True), repeat=11):
        sites = {i for i, bit in enumerate(state) if bit}
        if all(j - i not in (2, 5, 6, 9) for i, j in combinations(sorted(sites), 2)):
            assert any(sites <= superset for superset in orbit)
            counts["C11 possible attachment pattern"] += 1

    # Failure of two stronger claims. These are local, not host graphs.
    assert optimum(6, {0}) == 1      # zero remainder
    assert optimum(5, {1, 2}) == 0   # two protected contacts
    for item, count in counts.items():
        print(f"{item}: {count}")
    print(f"PASS for positive remainders through s={LIMIT}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    main()
