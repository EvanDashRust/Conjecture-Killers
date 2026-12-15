"""Exhaust the periodic words forced by saturating baseline powers four and eight.

Run with Python 3.10 or later. Arithmetic proofs justifying this finite domain
and the menu comparisons are in mixed_power_hub_density.md.
"""

from collections import Counter
from itertools import combinations, permutations, product

PERIOD = 32
ALL = (1 << PERIOD) - 1
SMALL_DYADICS = (4, 8, 16)
LEAF_SHIFTS = ((-2, -1), (-1, 1), (1, 2))
POWER_REPRESENTATIVES = (2, 4, 8, 16, 64)


def rotate(mask, count):
    count %= PERIOD
    return ((mask >> count) | (mask << (PERIOD - count))) & ALL


def oriented(mask, index, price):
    return ((mask >> ((index + price) % PERIOD)) & 1) and not (
        (mask >> ((index - price) % PERIOD)) & 1
    )


def class_matchings(left):
    """Find perfect matchings between the two left and two right slots."""
    right = set(range(4)).difference(left)
    matchings = []
    for targets in permutations(right):
        gaps = [(v - u) % 4 for u, v in zip(left, targets)]
        if all(gap in (1, 2) for gap in gaps):
            matchings.append(tuple((8 * u, 4 * gap) for u, gap in zip(left, gaps)))
    assert len(matchings) == 1
    return matchings[0]


def small_conflict(i, a, j, b):
    gaps = {(i - j) % PERIOD, (j - i) % PERIOD}
    return any(d - a - b in gaps and d > a + b for d in SMALL_DYADICS)


def check():
    classes = []
    for left in combinations(range(4), 2):
        right = set(range(4)).difference(left)
        mask = sum(1 << (8 * v) for v in right)
        classes.append((mask, class_matchings(left)))
    counts = Counter()
    for columns in product(classes, repeat=8):
        mask = sum(col[0] << j for j, col in enumerate(columns))
        if any(rotate(mask, distance) < mask for distance in range(1, PERIOD)):
            continue
        counts["rotations"] += 1
        served = [((j + u + a) % PERIOD, a)
                  for j, col in enumerate(columns) for u, a in col[1]]
        if len({i for i, _ in served}) < 16:
            continue
        counts["unique tips"] += 1
        if any(small_conflict(i, a, j, b) for i, a in served for j, b in served):
            continue
        counts["clean baseline"] += 1
        residue_survives = [True] * 3
        every_site_some_type = True
        exact_every_site = True
        for i, _ in served:
            candidates = {
                s: [q + s for q in POWER_REPRESENTATIVES
                    if q + s > 0 and oriented(mask, i, q + s)]
                for s in (-2, -1, 1, 2)
            }
            types = [bool(candidates[s] and candidates[t]) for s, t in LEAF_SHIFTS]
            residue_survives = [x and y for x, y in zip(residue_survives, types)]
            every_site_some_type &= any(types)
            if not exact_every_site:
                continue
            admissible = {
                s: any(all(not small_conflict(i, a, j, b) for j, b in served)
                       for a in choices)
                for s, choices in candidates.items()
            }
            exact_every_site &= any(admissible[s] and admissible[t]
                                    for s, t in LEAF_SHIFTS)
        counts["all two-leaf by residue"] += residue_survives[2]
        counts["all one-leaf by residue"] += residue_survives[1]
        counts["all no-leaf by residue"] += residue_survives[0]
        counts["variable types by residue"] += every_site_some_type
        counts["variable types and exact small tests"] += exact_every_site
    for key, value in counts.items():
        print(f"{key}: {value}")
    assert counts["rotations"] == 52496
    assert counts["unique tips"] == counts["clean baseline"] == 5008
    assert counts["variable types by residue"] == 295
    assert counts["variable types and exact small tests"] == 0


if __name__ == "__main__":
    check()

