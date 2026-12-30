"""Finite controls for mixed_station_sweeps.md and short_placement_margin.md.

No asymptotic input is verified here. Run with Python 3.10+ and assertions.
"""

from itertools import pairwise, product
from random import Random


def sweep(p, i, j, neg1, neg2, rng):
    # Turns 0 and 10, two station rungs 1,9, central boundaries 3,7.
    coords = []
    for _ in range(2):
        rail = [rng.randrange(2 * p)]
        for _ in range(10):
            rail.append(rail[-1] + 2 * p * rng.randint(1, 10))
        coords.append(rail)
    X, Y = coords
    Z = [x + y for x, y in zip(X, Y)]

    def span(side, a, b):
        k = 0 if side == 0 else p
        step = 1 if b > a else -1
        return [(s, k) for s in range(a, b + step, step)]

    def rung(a, k, ell):
        step = 1 if k < ell else -1
        return [(a, t) for t in range(k, ell + step, step)]

    path = []

    def add(new):
        if path:
            assert path[-1] == new[0]
            path.extend(new[1:])
        else:
            path.extend(new)

    if not neg1:
        add(rung(1, i, 0))
        add(span(0, 1, 0))
        add(rung(0, 0, p))
        add(span(1, 0, 3))
        left = -Z[0] + p + i + X[1] + Y[3]
    else:
        add(rung(1, i, p))
        add(span(1, 1, 0))
        add(rung(0, p, 0))
        add(span(0, 0, 3))
        add(rung(3, 0, p))
        left = -Z[0] + 3 * p - i + Y[1] + X[3]
    if rng.randrange(2):
        add(span(1, 3, 4))
        add(rung(4, p, 0))
        add(span(0, 4, 6))
        add(rung(6, 0, p))
        add(span(1, 6, 7))
        gain = 2 * p + X[6] - X[4] - Y[6] + Y[4]
    else:
        add(span(1, 3, 7))
        gain = 0
    if not neg2:
        add(span(1, 7, 10))
        add(rung(10, p, 0))
        add(span(0, 10, 9))
        add(rung(9, 0, j))
        right = Z[10] + p + j - X[9] - Y[7]
    else:
        add(rung(7, p, 0))
        add(span(0, 7, 10))
        add(rung(10, 0, p))
        add(span(1, 10, 9))
        add(rung(9, p, j))
        right = Z[10] + 3 * p - j - X[7] - Y[9]
    assert len(path) == len(set(path))
    length = 0
    for (a, s), (b, t) in pairwise(path):
        if a == b:
            assert abs(s - t) == 1
            length += 1
        else:
            assert abs(a - b) == 1 and s == t and s in (0, p)
            length += abs(coords[s // p][a] - coords[s // p][b])
    assert length == left + right + Y[7] - Y[3] + gain
    expected = (-i if neg1 else i) + (-j if neg2 else j)
    assert (length - expected) % (2 * p) == 0
    assert abs(length - gain - Z[10] + Z[0]) <= 8 * p + 5 * (Z[9] - Z[1])


def short(p, A):
    calls = 0
    list(range(1, p))
    powers = [2**e for e in range(A.bit_length()) if 2**e <= A]
    chosen = []

    def add(i):
        nonlocal calls
        if i == p:
            S = {(c + sign * j) % (2 * p) for j, c in chosen for sign in (-1, 1)}
            mid = sum(A <= 2 * j <= 2 * p - A for j, _ in chosen)
            assert len(S) >= len(chosen) + mid
            assert mid >= len(chosen) - 2 * ((A - 1) // 2)
            calls += 1
            return
        add(i + 1)
        for c in powers:
            if any((c + t + i - j).bit_count() == 1 for j, t in chosen):
                continue
            chosen.append((i, c))
            add(i + 1)
            chosen.pop()

    add(1)
    return calls


def arithmetic():
    mixed = 0
    for p in range(2, 11):
        for g in range(1, 2 * p + 1):
            if (2 * p) % g:
                continue
            for i, j in product(range(1, p), repeat=2):
                for c in range(g):
                    S = {(c + i) % g, (c - i) % g}
                    covered = {(a + sign * j) % g for a in S for sign in (-1, 1)}
                    direct = {
                        v for v in range(g) if 2 * v % g in {0, 2 * j % g, (-2 * j) % g}
                    }
                    for sigma in range(g):
                        both = {(-sigma + j) % g, (-sigma - j) % g}
                        assert (sigma in covered) == any(
                            (a + b) % g == 0 for a in both for b in S
                        )
                        assert (sigma in direct) == any(
                            (a + b) % g == 0 for a in both for b in both
                        )
                        mixed += 1
                    if p == 4 and abs(i - j) == 1 and g == 8:
                        assert (
                            any((a + b) % g == 0 for a in S for b in S)
                            or len(covered | direct) == g
                        )
    return mixed


def donor_pairs():
    types = set()
    n = 0

    def pair(i, c):
        return frozenset(((c - i) % 8, (c + i) % 8))

    def opp(S, T):
        return any((a + b) % 8 == 0 for a in S for b in T)

    for i, c in product(range(1, 4), range(8)):
        S = pair(i, c)
        if not opp(S, S):
            types.add(S)
            if i != 2:
                assert opp(S, pair(i, 0))
        for delta in (1, 2):
            T = pair(i, c + delta)
            assert opp(S | T, S | T)
            n += 1
    assert types == set(map(frozenset, ((1, 3), (5, 7), (1, 5), (3, 7))))
    for a, b in product(types, repeat=2):
        assert (a != b) == opp(a, b)
    return n


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    rng = Random(65464)
    count = 0
    for p in range(2, 19):
        for i, j in product(range(1, p), repeat=2):
            for a, b in product(range(2), repeat=2):
                sweep(p, i, j, a, b, rng)
                count += 1
    print("Distinct-site signed sweep traces", count)
    print("Mixed and repeated residue tests", arithmetic())
    print("Small changes in four-step wires", donor_pairs())
    print(
        "Short signed-image systems",
        sum(short(p, A) for p in range(2, 12) for A in range(1, p // 2 + 1)),
    )
