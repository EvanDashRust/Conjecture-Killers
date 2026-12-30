"""Independent arithmetic transfer of the two-sided subcubic fibre tests."""

from itertools import product
from math import comb


def profile(n, b, holes):
    for diff in range((2 * b + holes) // 6 + 1):
        a = n // 2 - diff
        c = n - a
        za = b + holes // 2 - 3 * diff
        zc = b + holes // 2 + 3 * diff
        if not holes and (za % 2 or zc % 2):
            continue
        for x, y in product(range(holes + 1), repeat=2):
            if x + y > holes or 2 * x > za or 2 * y > zc:
                continue
            left = (x, za - 2 * x, a - za + x)
            right = (y, zc - 2 * y, c - zc + y)
            if min(left + right) >= 0:
                yield left, right


def fibre(first, second):
    c = first[2]
    v = sum(second)
    for t in range(first[1] + 1):
        words = (v + t + 1) << c
        slots = 1 << v
        least = (words + slots - 1) // slots
        for r in range(2, least + 1):
            f2 = (r * r) // 4
            f4 = (3 * r * r) // 8
            if 42 * comb(r, 2) > (c + t) * f2:
                return False
            if 62 * comb(r, 2) > second[1] * f2 + second[2] * f4:
                return False
            if (
                r == least
                and (r % 2 == 0 and r & (r - 1))
                and words == r * slots
                and 42 * comb(r, 2) == (c + t) * f2
            ):
                return False
    return True


def exercise(holes, b):
    for n in range(122, 176, 2):
        for a, c in profile(n, b, holes):
            if fibre(a, c) and fibre(c, a):
                return n, a, c
    return None


def roots(n, low):
    def dyadic(k):
        return k >= 4 and k & (k - 1) == 0

    return tuple(
        sum(
            1
            for c in range(low, n + 1)
            if not dyadic(c) and c + d - 1 <= n
            for s in range(2, c // 2 + 1)
            if not dyadic(s + d) and not dyadic(c - s + d)
        )
        for d in (1, 2)
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    assert roots(71, 23) == (863, 832)
    print("chord and length-two ordinary root counts for N=71, c>=23", roots(71, 23))
    print("chord and length-two ordinary root counts for N=79, c>=41", roots(79, 41))
    for h, expect in (
        (2, [168, 166, 158, 148, 136]),
        (0, [168, None, 166, 164, 148, 146]),
    ):
        for b, answer in enumerate(expect):
            res = exercise(h, b)
            assert (res[0] if res else None) == answer
            print("bivalents", h, "monochrome", b, "first numeric profile", res)
