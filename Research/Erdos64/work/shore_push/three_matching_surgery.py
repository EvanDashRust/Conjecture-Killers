"""Enumerate local simple cycles in the 60-ring smoothing obstruction."""

from collections import Counter


def lengths(extra_edges):
    edges = [(i, (i + 1) % 60) for i in range(60)] + extra_edges
    adjacent = {}
    for u, v in edges:
        adjacent.setdefault(u, []).append(v)
        adjacent.setdefault(v, []).append(u)
    counts = Counter()
    for root in adjacent:
        used = {root}

        def extend(v, first):
            for w in adjacent[v]:
                if w == root and len(used) >= 3 and first < v:
                    counts[len(used)] += 1
                elif w > root and w not in used:
                    used.add(w)
                    extend(w, w if first is None else first)
                    used.remove(w)

        extend(root, None)
    return counts


a, c, b, d = 0, 10, 22, 42
physical = [(a, 60), (b, 60), (c, 61), (d, 61)]
crossing = lengths(physical)
assert crossing == {24: 1, 30: 1, 34: 3, 40: 1, 60: 1}
print("Crossing packet", sorted(crossing.items()))
physical_cycles = lengths(physical + [(60, 61)])
assert {k: v for k, v in physical_cycles.items() if k % 2 == 0} == crossing
for matching in [[(a, b), (c, d)], [(a, c), (b, d)], [(a, d), (b, c)]]:
    cycles = lengths(matching)
    dyadic = {k: v for k, v in cycles.items() if k & (k - 1) == 0}
    assert set(dyadic) == {32}
    print("Matching", matching, "dyadic lengths and counts", dyadic)
