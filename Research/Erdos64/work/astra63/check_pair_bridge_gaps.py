"""Independent finite controls of two steps in proper_pair_trees.md.

Positions are layers on an ordered bridge chain. Distinct contacts can
occupy the same layer. A proposed exceptional bridge can be kept only
if exactly one region straddles it. We permit arbitrary subsets of those
positions, even if no system of trees makes just that subset exceptional.
Run with assertions enabled, Python 3.10 or later.
"""

from collections import Counter
from itertools import chain, combinations_with_replacement
from random import Random


def check_order(regions, rng, counts, exhaustive):
    extent = max(max(r) for r in regions)
    available = []
    for k in range(extent):
        live = [(j, tuple(i for i, x in enumerate(reg) if x <= k))
                for j, reg in enumerate(regions) if min(reg) <= k < max(reg)]
        if len(live) == 1:
            available.append((k, live[0]))
    masks = (range(1 << len(available)) if exhaustive else
             [rng.getrandbits(len(available)), (1 << len(available)) - 1])
    for mask in masks:
        chosen = [item for i, item in enumerate(available) if mask >> i & 1]
        active = {j for k, (j, A) in chosen}
        inactive = set(range(len(regions))) - active
        partners = set(p for k, p in chosen)
        credit = 0
        used = set()
        paid = 0
        for (a, p), (b, q) in zip(chosen, chosen[1:]):
            if p != q:
                continue
            inside = {j for j, r in enumerate(regions) if any(a < x <= b for x in r)}
            if not inside:
                credit += 1
                continue
            assert inside <= inactive
            assert all(a < x <= b for j in inside for x in regions[j])
            assert not inside & used
            used.update(inside)
            paid += 1
        assert credit + paid == len(chosen) - len(partners)
        assert len(chosen) - credit <= len(partners) + len(inactive)
        assert len(partners) + len(inactive) <= sum(len(r) - 1 for r in regions)
        counts["lists"] += 1
        counts["repeated_with_contact"] += paid
        counts["empty_gap"] += credit
        counts["need_inactive_credit"] += len(chosen) - credit > len(partners)
        counts["sharp"] += len(chosen) - credit == sum(len(r) - 1 for r in regions)


def bridges():
    rng = Random(64350)
    counts = Counter()
    # A configuration with a required inactive payment. The split
    # of the first region is unchanged around the second region.
    check_order(((0, 4), (1, 3)), rng, counts, True)
    assert counts["need_inactive_credit"] and counts["sharp"]
    for positions, region_count in ((6, 2), (4, 3)):
        options = list(chain.from_iterable(
            combinations_with_replacement(range(positions), t) for t in (2, 3, 4)))
        for group in combinations_with_replacement(options, region_count):
            check_order(group, rng, counts, True)
    for _ in range(12000):
        regions = [tuple(rng.randrange(30) for _ in range(rng.randrange(2, 11)))
                   for _ in range(rng.randrange(1, 7))]
        check_order(regions, rng, counts, False)
    print("Bridge-list controls", dict(sorted(counts.items())))


def thresholds():
    # Exercise the tightest possible residual for each power at each L.
    # Any other admissible residual only decreases the error budget.
    counts = Counter()
    for L in range(3, 110):
        data = []
        for j in range(3, 15):
            D = 1 << j
            r = min(L - 1, D - 2*L)
            if r >= 2:
                assert D - r >= 2 * L
                assert r + 1 <= 2 * r - 1
                data.append((D, r))
        for k in (2, 3):
            for row in combinations_with_replacement(data, k):
                prices, offsets = zip(*row)
                counts["lists"] += 1
                counts["below_old_scale"] += min(prices) <= 3*L
                assert sum(offsets) < min(prices)
                if k == 3 and len(set(prices)) != 1:
                    # An unequal triple is already ruled out by a pair split.
                    continue
                nearby = [1 << j for j in range(2, 17)
                          if abs((1 << j) - sum(prices)) < sum(offsets)]
                if k == 2 and prices[0] == prices[1]:
                    assert nearby == [sum(prices)]
                else:
                    assert not nearby
    assert counts["below_old_scale"]
    print("Band controls", dict(sorted(counts.items())))


if __name__ == "__main__":
    assert __debug__
    thresholds()
    bridges()
