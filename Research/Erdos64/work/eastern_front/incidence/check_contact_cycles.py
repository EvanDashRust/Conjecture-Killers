#!/usr/bin/env python3
"""Literal checks for ContactCycles.md. Python 3.10+, no dependencies."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product

C = {4, 5, 6, 7}
D = {4, 8, 10}
LONG = {4, 7, 8, 9, 11, 12, 13, 16}

rows = (
    ("VAAVV", 5, 3, C),
    ("VAAVVAAV", 5, 5, D),
    ("DAXVV", 5, 3, C),
    ("DVXAV", 3, 5, C),
    ("DAXVVAAV", 5, 5, D),
    ("DAAVVAAV", 5, 5, D),
    ("DAAVVXAD", 5, 5, D),
    ("AAVVAXVD", None, 3, None),
    ("AAAAAVVAXVD", None, 3, None),
    ("DAAAVVAAVVXXVVAAD", 7, 5, LONG),
)


def check_row(word, left, right, pair):
    s = len(word)
    owner = [i for i, c in enumerate(word, 1) if c in "VD"]
    neighbors = defaultdict(set)
    for a, b in [(-1, 1), (-2, s)] + [(0, a) for a in owner] + [
        (a, a + 1) for a in range(1, s)
    ]:
        neighbors[a].add(b)
        neighbors[b].add(a)

    def dfs(start, stop):
        lengths = set()

        def visit(path):
            if path[-1] == stop:
                lengths.add(len(path) - 1)
            else:
                for x in neighbors[path[-1]]:
                    if x not in path:
                        visit(path + [x])

        visit([start])
        return lengths

    for tail, site, odd in ((-1, 1, left), (-2, s, right)):
        if odd is None:
            continue
        assert site in owner
        radial = {2 + abs(site - a) for a in owner}
        assert radial == dfs(tail, 0)
        assert {2, 6, odd} <= radial
    if pair is not None:
        menu = {s + 1} | {4 + a - 1 + s - b for a, b in combinations(owner, 2)}
        assert menu == dfs(-1, -2)
        assert pair <= menu
        print(word, sorted(menu))
    else:
        print(word, "single radial", sorted(dfs(-2, 0)))


def check_scores():
    for i, o in product(range(3), repeat=2):
        j = i + o
        if j < 2:
            continue
        for typ in ("C", "D") if i == 2 else ("-",):
            scores = []
            for mask in product((0, 1), repeat=j):
                if sum(mask) % 2:
                    continue
                if sum(mask) == 0:
                    score = 0
                elif sum(mask) == 4:
                    score = 4
                elif sum(mask[:i]) == 0:
                    score = 0
                elif sum(mask[:i]) == 1:
                    score = 2
                else:
                    score = -1 if typ == "C" else 2
                scores.append(score)
            assert len(scores) == 2 ** (j - 1)
            average = Fraction(sum(scores), len(scores))
            assert 8 * average >= 7 * (j - 2) - 4 * int(typ == "C")
            print("score", i, o, typ, str(average))


def check_small_menus(limit):
    # All multisets of the six minimal menu types within this order limit.
    # Each bitset stores attainable lengths. No use of the interval proof.
    menus = [{2, 3, 6}, {2, 5, 6}, {2, 6, 7}, C, D, LONG]
    dyadic = sum(1 << (1 << j) for j in range(12))
    assert 16 * limit < 2**11
    n, first = 0, limit + 1

    def visit(index, r, c, d, sums):
        nonlocal n, first
        k = r + 2 * c + 2 * d
        if k > limit:
            return
        if k >= 3:
            n += 1
            if not (sums & dyadic):
                assert c >= 8 and 2 * r + 2 * d - c <= -5
                first = min(first, k)
        for j in range(index, 6):
            shifted = 0
            for length in menus[j]:
                shifted |= sums << length
            visit(j, r + (j < 3), c + (j == 3), d + (j > 3), shifted)

    visit(0, 0, 0, 0, 1)
    assert first == 17
    print("menu multisets through order", limit, n, "first miss", first)


if __name__ == "__main__":
    for row in rows:
        check_row(*row)
    check_scores()
    check_small_menus(32)
