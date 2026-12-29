"""Small arithmetic controls for monotone_track_bands and signed_cross_rungs."""

from itertools import product


def rank_test():
    # Subject to deletion of one site per rail. When ranks differ by >=2,
    # a prescribed rung at the neighboring intermediate rank joins the sides.
    count = 0
    for a, b in product(range(40), repeat=2):
        if abs(a - b) < 2:
            continue
        j = a + (1 if a < b else -1)
        assert min(a, b) < j < max(a, b)
        count += 1
    print("separated blocking ranks", count)
    tested = 0
    for left, right in product(range(40), repeat=2):
        if abs(left - right) > 1:
            continue
        for u in range(left + 1):
            for v in range(right, 40):
                assert max(min(u, v), min(left, right)) <= min(
                    max(u, v), max(left, right)
                )
                tested += 1
    print("nearby blockers and rank intersection", tested)


def rank_changes():
    count = 0
    for a, b, c, d, p, q, r in product(range(1, 5), repeat=7):
        h12 = p + q + a - c
        h23 = q + r + b - d
        h13 = p + r + a + b - c - d
        assert h13 == h12 + h23 - 2 * q
        assert h12 or h23 or h13
        s12 = a + c - p - q
        s23 = b + d - q - r
        s13 = a + b + c + d - p - r
        assert s13 == s12 + s23 + 2 * q
        if s12 >= 0 and s23 >= 0:
            assert s13 > s12
        count += 1
    print("monotone and reversed triple tests", count)


def signed():
    count = 0
    for dx, dy, p, q in product(range(1, 9), repeat=4):
        # i is to the left and above j in the free rectangle.
        x, y = 0, dy
        u, v = dx, 0
        a = y + p - x
        b = v + q - u
        s = p + q + (u - x) - (y - v)
        assert s + a - b == 2 * p + 2 * dx
        count += 1
    print("signed free-rectangle tests", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    rank_test()
    rank_changes()
    signed()
