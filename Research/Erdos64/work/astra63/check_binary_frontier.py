"""Local arithmetic checks for the weighted-frontier proof."""

from itertools import product
from random import Random


def close_bounds():
    checked = 0
    for h in range(2, 10):
        for overshoot, a, other, c, last in product(
            range(4 * h + 1),
            range(2, h + 1),
            range(4, 2 * h + 1),
            range(4, 2 * h + 1),
            range(2 * h),
        ):
            err = overshoot + 2 * a + other - 2 * c - last
            assert abs(err) <= 8 * h
            checked += 1
    print("Twice-distance closure checks", checked)


def budget():
    checked = 0
    for h in range(2, 64):
        for m in range(2, h):
            for width in range(1, h - m + 1):
                if m > 15 * width:
                    continue
                for credit in range(h + 1):
                    z = width if credit >= width else 0
                    fresh = credit + m - z
                    excess = max(0, fresh - h)
                    assert fresh >= 0 and excess <= 15 * z
                    checked += 1
    print("One-step credit checks", checked)
    rng = Random(22173)
    for h in (4, 8, 20, 70, 300):
        for b in (1, 3, 6, 15):
            for _ in range(100):
                credit = rng.randrange(h + 1)
                M = Z = 0
                for _ in range(32):
                    run = rng.randrange(b + 1)
                    credit = min(h, credit + 2 * run)
                    M += 2 * run
                    width = rng.randrange(1, h - 1)
                    m = rng.randint(2, min(15 * width, h - width))
                    z = width if credit >= width else 0
                    credit = min(h, credit + m - z)
                    M += m
                    Z += z
                    assert Z <= M + h
                    assert 2 * M + Z <= 2 * ((17 + 2 * b) * Z + h + 2 * b)
    print("Selected descent prefixes", 5 * 4 * 100 * 32)


def plain():
    n = 0
    for h in range(16, 2001):
        for a in range(h // 4 + 1):
            if (h - a) % 2:
                continue
            t = (h - a) // 2
            assert 4 * (a + t + 1) <= 3 * h
            n += 1
    print("Plain frontier midpoint checks", n)


if __name__ == "__main__":
    assert __debug__
    plain()
    budget()
    close_bounds()
    print("All checks passed")
