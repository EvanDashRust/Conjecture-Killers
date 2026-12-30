"""Integer bounds for mixed_even_odd_bank.md. Run Python 3.10+ with assertions."""

from functools import cache


@cache
def pairs(r):
    i, w = 1, 1
    while w < r + 2 * i:
        v = min(w + 1, 2 * r - 1)

        def ok(u):
            q, b = divmod(2 * r, u + v)
            return u * q + min(u, b) < r - 2 * i

        if not ok(1):
            return 0, 0
        # Monotonicity is unnecessary. Every chosen u gets a direct check.
        u, v0 = 1, v + 1
        while v0 - u > 1:
            mid = (u + v0) // 2
            if ok(mid):
                u = mid
            else:
                v0 = mid
        assert ok(u)
        i += 1
        w += u
    return r - 2 * i, w


def test(m, r):
    C = 3 * m // 2 + 2
    l = m - 2 * r

    def wide(u):
        return u >= 2 * m and 3 * u >= (r + 9) * C

    if 3 * l < C:
        return False
    a, w = pairs(r)
    if not a:
        return False
    # Discard a single odd-block gain after producing the pairs.
    for h in range(a // 2):
        if (
            2 * m - 2 * a + 1 + (h + 1) * (h + 2) // 2 - h * (2 * a - h - 1) // 2
            > w + 1
        ):
            continue
        if m - a + h * (h + 1 - a) > w + 1:
            continue
        H = h + 1
        if wide(w + (a - 2 * H) * l + a * (a - 1) // 2 - H * (H - 1)):
            break
    else:
        return False
    # No consecutive gains in the even block.
    A = r // 2
    for j in range(2, A // 2, 2):
        if m - (j + 2) * A + (j * j + 2 * j + 2) > 0:
            continue
        if (A - 2 * (j + 1)) * l + A * (A - 1) - 2 * (j + 1) * j - (m - 1) < 2 * m:
            continue
        if wide(r * (m - r - 1) - 2 * (j + 2) * m):
            return True
    return False


if __name__ == "__main__":
    assert __debug__
    start = 2400
    for m in range(2399, 99, -1):
        if not any(test(m, r) for r in range(m // 5, m // 4 + 1)):
            break
        start = m
    print("All half-lengths from", start, "through 2399")
    for m in range(400, 410):
        assert 2 * 5 ** (m // 10 - 1) * 5 > 6 * m * 4 ** (m // 10 - 1)
    print("Growth base through 409 checked")
