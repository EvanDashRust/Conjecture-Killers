"""Local disjointness controls for the elementary-layer extension.

Lengths in this script are measured in c-edge units.  Only the actual
attachment sites of those paths have been represented, as in the proof.
"""
from collections import Counter


def test(p, d, a, b):
    def shift(u, v, sign=1):
        return tuple((x + sign * y) % p for x, y in zip(u, v))

    z = (0, 0)

    def lap(word, root=z):
        labels = [(root, 0)]
        side = 0
        for j, signal in enumerate(word):
            if d and side != j % 2:
                side ^= 1
                labels.append((root, side))
            root = shift(root, a if j % 2 == 0 else b, signal)
            labels.append((root, side))
        if side:
            labels.append((root, 0))
        assert labels[0] == labels[-1] and len(set(labels)) == len(labels) - 1
        return labels[:-1]

    if a == z and b == z:
        first = [(z, 0)]
        second = [(z, d)]
        connector = [(z, 0)] + ([(z, 1)] if d else [])
    elif a == z:
        first = [(z, 0)]
        second = [(b, 0)]
        connector = [first[0]] + ([(z, d), (b, d)] if d else []) + [second[0]]
    else:
        if a == b:
            first = lap([1, -1])
            start = a
        else:
            first = lap([1, 1, -1, -1])
            start = shift(a, b)
        L = len(first)
        connector = [(start, 0)]
        for _ in range(L):
            start = shift(start, a)
            connector.append((start, 0))
        if a == b:
            second = lap([1, -1], start)
        else:
            sign = -1 if b[1] == 0 and b[0] >= L + 3 else 1
            second = lap([1, sign, -1, -sign], start)

    assert connector[0] in first and connector[-1] in second
    assert set(first) & set(second) == (set(connector) if len(connector) == 1 else set())
    assert len(set(connector)) == len(connector)
    assert not set(connector[1:-1]) & (set(first) | set(second))
    actual = len(first) + len(second) + 2 * len(connector) - 2
    assert actual & (actual - 1) == 0
    return actual


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    z, e, f = (0, 0), (1, 0), (0, 1)
    stats = Counter()
    for p in range(31, 501):
        if any(p % j == 0 for j in range(2, p)):
            continue
        for d in (0, 1):
            for a, b in [(z, z), (z, e), (e, e), (e, f)] + [
                    (e, (j, 0)) for j in range(2, (p + 1) // 2)]:
                stats[d, test(p, d, a, b)] += 1
    print("Two-lobe placements over primes 31 through 499", sum(stats.values()))
    for (d, cost), count in sorted(stats.items()):
        print("d/c", d, "charge/c", cost, "cases", count)
