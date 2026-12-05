"""Exact finite cap test for two paired ordinary stages at one dyadic scale."""

from itertools import combinations_with_replacement, product


SHIFTS = [(-2,), (-1,), (0,), (1, 2), (3, 4, 5, 6)]


def powers(bound):
    x = 4
    while x <= bound:
        yield x
        x *= 2


def minimal_sets(states):
    kept = []
    for menu in sorted(set(states), key=lambda m: (len(m), sorted(m))):
        if not any(other <= menu for other in kept):
            kept.append(menu)
    return kept


def arm_menus(D, s):
    a = D + s
    f = 2 * a + 1
    states = [frozenset((a, f - 1, f))]
    for shifts in SHIFTS:
        hits = {power - h for power in powers(f + max(shifts)) for h in shifts
                if a <= power - h <= f}
        states = minimal_sets(menu | {x} for menu in states for x in hits)
    return states


def side_menus(D, s, flag):
    possible = {}
    offsets = (2, 3) if flag else (1,)
    ds = set(powers(4 * (D + s) + 2 + max(offsets)))
    for A, B in combinations_with_replacement(arm_menus(D, s), 2):
        sums = frozenset(a + b for a in A for b in B)
        if not any(v + offset in ds for v in sums for offset in offsets):
            possible.setdefault(sums, (A, B))
    return {sums: possible[sums] for sums in minimal_sets(possible)}


def solve(D, f, g):
    sides = {s: side_menus(D, s, f) for s in range(-3, 3)}
    rights = sides if f == g else {t: side_menus(D, t, g) for t in sides}
    offsets = [l + r for l in ((1, 2) if f else (0,))
               for r in ((1, 2) if g else (0,))]
    ds = set(powers(8 * (D + 2) + 4 + max(offsets)))
    print('scale', D, 'flags', (f,g), 'side counts',
          [len(m) for m in sides.values()], [len(m) for m in rights.values()])
    print('  offsets       four arm menus when feasible')
    survivors = []
    pairs = combinations_with_replacement(sides, 2) if f == g else product(sides, rights)
    for s, t in pairs:
        for A, B in product(sides[s], rights[t]):
            if not any(d - offset - a in B for a in A for d in ds for offset in offsets):
                witness = [sorted(p) for p in sides[s][A] + rights[t][B]]
                print(f'  {(s, t)}    {witness}')
                survivors.append((s, t))
                break
    print('feasible', survivors)
    return survivors


if __name__ == '__main__':
    for D in (32, 64):
        for f, g in combinations_with_replacement((False, True), 2):
            solve(D, f, g)
