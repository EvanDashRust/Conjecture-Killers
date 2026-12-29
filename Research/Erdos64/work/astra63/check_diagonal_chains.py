"""Small arithmetic and local-path checks for diagonal chains."""

from itertools import combinations, product

A = (2, 5)
D = (3, 4)
T = (2, 3)


def power(n):
    return n >= 4 and n & (n - 1) == 0


def add(*rows):
    s = {0}
    for row in rows:
        s = {v + a for v in s for a in row}
    return tuple(sorted(s))


def hit(s):
    return any(power(v) for v in s)


def ordinary(h, x, q):
    return tuple(
        sorted(
            {
                2 * h + 2 * x + q + i + 3 * j
                for i in range(x + q + 1)
                for j in range(h - q + 1)
            }
        )
    )


def turn(u, v):
    assert u != v
    return A if (u - v) % 5 in (1, 4) else D


def short():
    # At v use 0 for incoming socket, 4 for closure to preceding pivot.
    # Exit via 3. At p take 0 incoming, 1 old continuation.
    assert turn(0, 4) == A and turn(0, 3) == D and turn(4, 3) == A
    assert turn(0, 1) == A and turn(1, 4) == D
    old = set(add(A, A, D))
    new = set(add(D, A))
    u = tuple(sorted(old | new))
    assert u == (5, 6, 7, 8, 9, 10, 11, 13, 14)
    print("Three-site row", u)
    v = (5, 6) + tuple(range(8, 15))
    for i in (3, 4):
        assert turn(1, i) == D
        row = set(add(A, D)) | set(add(turn(0, i), A, T, T))
        assert set(v) <= row
        print("Two-site row", tuple(sorted(row)))
    assert add(v, D) == tuple(range(8, 19))
    return u, v


def ordinary_checks():
    for h in range(1, 19):
        for x in range(0, 2 * h + 1, 2):
            for q in range(min(4, h) + 1):
                row = ordinary(h, x, q)
                assert row == add(*([A] * (h - q) + [D] * q + [T] * x))
                if x + q >= 2:
                    assert len(row) == row[-1] - row[0] + 1
                if (
                    x == 0
                    and h >= 2
                    and (
                        q == 2
                        or (q == 3 and h >= 4)
                        or h in (2, 4)
                        or (q == 1 and h in (3, 4, 6, 7))
                    )
                ):
                    assert hit(row)
                if x == 2 and (h == 1 or h >= 3 and q <= 3 and (h, q) != (5, 3)):
                    assert hit(row)
                if x == 4 and h == 2:
                    assert hit(row)
    print("Ordinary table through 18 passed")


def arithmetic(block3, block2):
    n = 0
    for h in range(2, 30):
        for f, g in product(range(4), repeat=2):
            h0 = h - 3 * f - 2 * g
            if h0 < 0:
                continue
            for x in range(0, h + 2, 2):
                if f and x == 0:
                    continue
                if x == 0 and g == 0:
                    continue
                for q in range(min(3, h0) + 1):
                    sums = add(ordinary(h0, x, q), *([block3] * f + [block2] * g))
                    lo = 2 * h + 2 * x + q - f + g
                    assert (
                        sums[0] == lo and sums[-1] == 2 * lo + h - x - 3 * q + f + 2 * g
                    )
                    if x >= 2 or q >= 1 and g:
                        assert len(sums) == sums[-1] - sums[0] + 1
                    for r in (0, 1, 2):
                        if not r <= q <= r + 1:
                            continue
                        lower = f + 2 * g + (-1 if r == 0 else 6 * (r - 1))
                        if h - x < lower:
                            continue
                        n += 1
                        if not hit(sums):
                            assert (
                                f == g == 0
                                and r <= 1
                                and x == h
                                and q > 0
                                and (h == 2 or power(h))
                            )
    print("Arithmetic instances", n)
    n = 0
    for i, j in combinations((2, 4, 8, 16, 32, 64, 128), 2):
        h = j - i + 2
        for long, skip, q in product((0, 1), (0, 1), range(1, 5)):
            if skip and (i == 2 or not long or q > 3):
                continue
            x = j - i + 4 * long
            assert hit(ordinary(h - skip, x - skip, q))
            n += 1
    print("Middle instances", n)


if __name__ == "__main__":
    assert __debug__
    ordinary_checks()
    arithmetic(*short())
    print("All checks passed")
