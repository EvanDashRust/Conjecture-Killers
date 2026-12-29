"""Exhaustive small offset-tree and independent-change tests."""

from itertools import product


def residuesets(h):
    return [
        {r for r in range(1, 2 * h + 1) if mask >> (r - 1) & 1}
        for mask in range(1 << (2 * h))
    ]


def audit_node(leaves, level):
    if not level:
        return leaves[0], 0
    half = 1 << (level - 1)
    x = audit_node(leaves[:half], level - 1)
    if x is None:
        return None
    y = audit_node(leaves[half:], level - 1)
    if y is None or any((4 * level - u) in y[0] for u in x[0]):
        return None
    sets = x[0] | y[0]
    charge = sum(4 * level - u in sets for u in sets)
    assert charge <= 2 * len(sets) - len(x[0]) - len(y[0])
    return sets, len(leaves) * charge + x[1] + y[1]


def alloffsets():
    h = 2
    count = 0
    for leaves in product(residuesets(h), repeat=1 << h):
        result = audit_node(leaves, h)
        if not result:
            continue
        sets, bill = result
        actual = sum(
            sum((x + y) % 4 == 0 for x, y in product(s, repeat=2)) for s in leaves
        )
        even_sq = sum(sum(x % 2 == 0 for x in s) ** 2 for s in leaves)
        assert actual <= bill <= 2 * len(leaves) * len(sets)
        assert even_sq <= 2 * actual
        # An even progression of length m prescribes m directions. Adjacent
        # pairs in an odd progression prescribe m-1 directions.
        for first in range(1, 2 * h + 1):
            for size in range(1, 1 + (2 * h - first) // 2 + 1):
                wanted = {first + 2 * i for i in range(size)}
                hits = sum(wanted <= s for s in leaves)
                assert hits * (1 << (size - first % 2)) <= len(leaves)
        count += 1
    print("valid labelled offset systems at depth two", count)


def changes():
    count = 0
    for n in range(1, 10):
        for jumps in product((1, 2), repeat=n):
            prices = [0]
            for d in jumps:
                prices.append(prices[-1] + d)
            sums = {0}
            for d in jumps:
                sums |= {v + d for v in sums}
            assert all(2 * i in sums for i in range(n // 2 + 1))
            for r in range(4):
                miss = sum(x % 4 != r for x in prices)
                assert 2 * miss >= n
                count += 1
    print("monotone variable change and residue comparisons", count)


def ring():
    total = 0
    for h, v in product(range(100, 1001, 10), range(3, 17)):
        if h < 6 * v:
            continue
        m = h // (2 * v)
        for a in range(1, v):
            assert m >= 3 and 3 * v * m * (a + 1) >= h and 2 * m * v <= h
            total += 1
    print("interior donor range checks", total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    alloffsets()
    changes()
    ring()
