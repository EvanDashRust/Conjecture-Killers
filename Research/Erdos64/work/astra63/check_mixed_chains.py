"""Finite arithmetic checks for short and long connectors."""

from itertools import product

from check_diagonal_chains import hit, ordinary


def check_phases():
    cases = 0
    for small, big in product((8, 16, 32, 64, 128), repeat=2):
        if small >= big:
            continue
        for d, removed in product((0, 1, 2), (0, 1, 2)):
            if removed > d:
                continue
            for f in range(2):
                for q in range(1, 5 - int(bool(removed))):
                    c = d - removed
                    n = big - small + 2 + 2 * c
                    W = 3 * f - 3 - 2 * c - 2 * int(bool(removed))
                    L = 2 * n + q - f
                    R = 2 * L + W - 3 * q
                    assert hit(range(L, R + 1)), (small, big, d, removed, f, q, L, R)
                    cases += 1
    print("Middle intervals", cases)


def check_suffix():
    cases = 0
    for h in range(3, 130):
        for x in range(2, h + 2):
            n = h + x
            for r in range(4):
                for q, f in product((r, r + 1), range(3)):
                    w = h - x
                    W = w + f
                    if W < 2 * f + (-1 if r == 0 else 7 * (r - 1)):
                        continue
                    L = 2 * n + q - f
                    R = 2 * L + W - 3 * q
                    if not hit(range(L, R + 1)):
                        assert n & (n - 1) == 0 and n >= 8
                        assert (q, f, W) in ((1, 0, 0), (2, 0, 0), (2, 1, 3))
                    cases += 1
    print("Suffix intervals", cases)


def check_small():
    for h in range(3, 18):
        for q in range(4):
            for x in (1, 2, 3):
                if not hit(ordinary(h, x, q)):
                    assert (
                        (x == 1 and q == 0 and h >= 8)
                        or (x == 1 and q == 3 and h in (3, 6))
                        or (x == 2 and q == 3 and h == 5)
                    or (x == 3 and q == 3 and h in (4, 5))
                    )
    for h in range(7, 17):
        assert hit(ordinary(h, 0, 1)) or hit(ordinary(h - 4, 1, 0))
    print("Small tests passed")


if __name__ == "__main__":
    assert __debug__
    check_small()
    check_suffix()
    check_phases()
    print("All checks passed")
