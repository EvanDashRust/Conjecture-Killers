"""Arithmetic tests for finite_bipartite_gap.md, not a graph census."""

from itertools import combinations, product


def orientation(a, b, y):
    def bill(h):
        return 2 * min(h, b) - max(0, y - max(0, b - h))

    return bill(60) <= 2 * a - 4 and bill(62) <= 2 * a - 2 and (b - y < a or a >= 64)


def profile(z):
    best = 129
    rows = []
    for a in range(5, 65):
        for b in range(a, 129 - a):
            for x in range(z + 1):
                y = z - x
                if (
                    x > a
                    or y > b
                    or not orientation(a, b, y)
                    or not orientation(b, a, x)
                ):
                    continue
                if a + b < best:
                    best = a + b
                    rows = []
                if a + b == best:
                    rows.append((a, b, x, y))
    return best, rows


def local():
    # Odd total and all three single-bit counts even.
    masks = [
        s
        for s in product(range(2), repeat=3)
        if sum(s) % 2 and all((sum(s) - x) % 2 == 0 for x in s)
    ]
    assert masks == [(1, 1, 1)]
    pairs = list(map(set, combinations(range(3), 2)))
    assert all(len(x & y) == 1 and len(x ^ y) == 2 for x, y in combinations(pairs, 2))
    print("three pair parities", masks[0])
    for N in range(42, 2001):
        d = (3 * N) // 2
        assert 3 * N - 1 <= 2 * d < 3 * (N + 1) - 1 and 3 * N - 1 > 2 * (d - 1)
    print("ceiling equality checked through N=2000")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    local()
    for z, expect in enumerate((128, 128, 126, 125, 123, 123, 122, 120)):
        n, rows = profile(z)
        assert n == expect
        print("deficit", z, "lower order", n, "profiles", rows)
