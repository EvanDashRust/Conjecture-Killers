"""Integer checks for the one-parity exit argument. Python 3.10+."""

from functools import cache


@cache
def reserve(r):
    i, w = 1, 1
    while w < r + 2 * i:
        v = min(w + 1, 2 * r - 1)
        for u in range(v, 0, -1):
            if r - 2 * i > u * (2 * r // (u + v)) + min(u, 2 * r % (u + v)):
                i += 1
                w += u
                break
        else:
            return (0, 0)
    return r - 2 * i, w


def accepts(m, r):
    if 8 * r >= m:
        return False
    low = m - 4 * r

    def test(w):
        return w >= m and 3 * w >= (r + 3) * (m + 2)

    a, w = reserve(r)
    if not a:
        return False
    for j in range(1, a // 2 + 1):
        h = j - 1
        if m - 2 * a + 1 + (h + 2) * (h + 1) // 2 - h * (2 * a - h - 1) // 2 > w + 1:
            continue
        if test(2 * w + (a - 2 * j) * low + a * (a - 1) - 2 * j * (j - 1)):
            break
    else:
        return False
    A = (r + 1) // 2
    for j in range(3, A // 2 + 1):
        h = j - 3
        if m - (h + 4) * A + h * h + 4 * h + 9 > 1:
            continue
        if (A - 2 * j) * low + 2 * A * (A - 1) - 4 * j * (j - 1) < m:
            continue
        if test(r * low + 2 * r * (r - 1) - 2 * j * m):
            return True
    return False


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    start = 2561
    for m in range(2560, 100, -1):
        if not any(accepts(m, r) for r in range(m // 8, 5, -1)):
            break
        start = m
    print("Consecutive scale parameters", start, "through", 2560)
    assert start == 969
