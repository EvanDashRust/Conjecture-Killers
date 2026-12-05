"""Sharp interval from one triangle, Seven A and Fifteen comparison per group.

Use integer bit masks. An exponent i in a one-group mask means offset i-2.
No graph generation or numerical length cutoff enters the enumeration.
"""

from itertools import product


def mask(values):
    return sum(1 << (i + 2) for i in set(values))


def sumset(a, b):
    result = 0
    while b:
        lowest = b & -b
        result |= a << (lowest.bit_length() - 1)
        b ^= lowest
    return result


def first_missing(rows, groups):
    guaranteed = rows[0]
    for row in rows[1:]:
        guaranteed &= row
    i = 0
    while guaranteed & (1 << (2 * groups + i)):
        i += 1
    return i


def check_other_fusions(menu):
    assert {-3, -2, -1, 0, 1} <= menu
    for saved in range(3):
        for lo, hi in ((2, 3), (4, 7), (6, 15)):
            assert menu.intersection(range(lo - saved, hi - saved + 1))


def main():
    choices = list(product(range(2, 4), range(4, 8), range(6, 16)))
    singles = {mask([-2, -1, 0, 1, *t]) for t in choices}
    doubles = {sumset(x, y) for x, y in product(singles, repeat=2)}
    triples = {sumset(x, y) for x, y in product(doubles, singles)}
    print(f"labelled single menus {len(choices)}, distinct single menus {len(singles)}")
    for n, rows in [(2, doubles), (3, triples)]:
        stop = first_missing(list(rows), n)
        print(f"{n} groups, {len(rows)} distinct sums, first missing nonnegative offset {stop}")
        assert stop == {2: 7, 3: 14}[n]
    a, b = {-3, -2, -1, 0, 1, 3, 5, 15}, {-3, -2, -1, 0, 1, 2, 4, 14}
    for menu in (a, b):
        check_other_fusions(menu)
    assert 7 not in {x+y for x, y in product(a, repeat=2)}
    assert 8 not in {x+y for x, y in product(a, b)}
    print("Both three-donor offset obstructions pass all individual cap fusions")


if __name__ == "__main__":
    main()
