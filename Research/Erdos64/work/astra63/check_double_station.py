"""Finite checks of the two-sided station argument and its limits."""

from collections import Counter
from itertools import product
from random import Random

RNG = Random(640221)


def shift_test():
    out = Counter()
    for t in range(1, 5):
        for x, c in product(range(1, 8), repeat=2):
            for y in range(x + 2 * c + 2 * t + 1, x + 2 * c + 3 * t + 1):
                p = 1 << (10 * (c + x + y + t)).bit_length()
                for q in [p // 4, p // 2, p, p * 2, p * 4]:
                    for e, f in product(range(1, t + (x + 1) // 2), range(1, t + (y + 1) // 2)):
                        left = q + f - c
                        if left <= y:
                            continue
                        total = p + e + left - c
                        power = 1 << ((total - 1).bit_length() - 1)
                        if 2 * (total - power) < 2 * t + x + y:
                            assert q == p and power == 2 * p
                            out["equal"] += 1
                        else:
                            out["excluded"] += 1
    return out


def check_window():
    for _ in range(10000):
        c = RNG.randint(1, 100)
        t = RNG.randint(1, 100)
        w = 100 * (c + t + 1) + 1
        a, b = RNG.randint(1, 12 * c), RNG.randint(1, 12 * c)
        g = RNG.randint(w // 2 - 2, 2 * c * w - a - b)
        assert 2 * t + g + (a + b) / 2 < 2 * g
        assert 2 * g + 2 * t + (a + b) / 2 < 10 * (c + t) * w
        # Closure with four very large arms using even the shortest intervals allowed.
        q = [RNG.randint(10 * (c + t) * w + 1, 1000 * (c + t) * w) for _ in range(4)]
        hits = 0
        for i, j, d in [(0, 1, a), (2, 3, b), (0, 2, a + g), (1, 3, b + g)]:
            low = q[i] + q[j] + d
            high = 2 * (q[i] + q[j]) - 2 * t + d
            if (1 << (low - 1).bit_length()) <= high:
                hits += 1
        assert hits


def check_one_sided():
    a = [(1 << (i + 5)) + 2 for i in range(200)]
    b = [1 << (i + 5) for i in range(199)]
    count = 0
    for i in range(len(a)):
        cost = 0
        for j in range(i + 1, len(a)):
            cost += b[j - 1]
            low = a[i] + a[j] + cost
            high = 2 * low + 2 - 11 * (j - i)
            assert low == (1 << (j + 6)) + 4
            assert (1 << (low - 1).bit_length()) > high
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("crossing choices", dict(shift_test()))
    check_window()
    print("bounded-average four-arm windows 10000")
    print("one-sided interval pairs", check_one_sided())
    print("OK")
