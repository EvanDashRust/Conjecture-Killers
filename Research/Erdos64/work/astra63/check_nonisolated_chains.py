"""Arithmetic checks for nonisolated long sockets.
Normal Python 3.10+; no third-party modules.
"""

from itertools import product

from check_diagonal_chains import A, D, T, add, hit, short

C = tuple(range(4, 10))
E4 = tuple(range(7, 19))
M = (5, 6) + tuple(range(8, 14))
H = (3, 4) + tuple(range(10, 15))


def menus():
    E, V = short()
    assert set(C) == set(add(A, D)) | set(add(T, A))
    assert set(E4) == set(add(C, A, D)) | set(add(A, D, A))
    assert set(M) == set(add(D, A, D)) | set(add(D, A))
    # The triangle chain goes from 0 to 2 on the pentagon.
    assert set(H) == set(D) | set(add((4, 5), T, T, T))
    print("Collision chain", C)
    print("Four-site row", E4)
    print("Truncated row", M)
    print("Twin sockets", H)
    return E, V


def mask_sum(mask, row):
    m = 0
    for t in row:
        m |= mask << t
    return m


def twin_check(E, V):
    witnesses = sum(1 << v for v in (4, 8, 16, 32, 64, 128, 256, 512))
    cases = 0
    # Enumerate h<=23, x+q<=4. M has at most one occurrence.
    for x in (0, 2, 3, 4):
        for q in range(5 - x):
            for s in range(1, 24 - q):
                base = 1
                for row in [H] * s + [T] * x + [D] * q:
                    base = mask_sum(base, row)

                def branch(M0, h, rows):
                    nonlocal cases
                    if rows:
                        row, width, cap = rows[0]
                        for _ in range(cap + 1):
                            if h > 23:
                                return
                            branch(M0, h, rows[1:])
                            M0 = mask_sum(M0, row)
                            h += width
                    elif h >= 3:
                        cases += 1
                        assert M0 & witnesses, (h, M0)

                branch(
                    base,
                    q + s,
                    [
                        (M, 3, 1),
                        (C, 2, (x + 1) // 2),
                        (E, 3, 0 if x == 0 else 7),
                        (E4, 4, 0 if x == 0 else 5),
                        (V, 2, 11),
                        (A, 1, 23),
                    ],
                )
    print("Small twin rows", cases)


def check_middle():
    ntested = 0
    powers = (4, 8, 16, 32, 64)
    for small, big in product(powers, powers):
        if small >= big:
            continue
        for long, skip, f, q in product(range(2), range(2), range(2), range(1, 5)):
            if skip and (not long or q > 3 or small == 4):
                continue
            n = big - small + 2 + 4 * long - 2 * skip
            # Lower bound W >= -4-4c+3f, improved at small=4 by 4.
            W = -4 - 4 * long + 3 * f + 4 * (small == 4)
            L = 2 * n + q - f
            R = 2 * L + W - 3 * q
            assert hit(range(L, R + 1)), (small, big, long, skip, f, q, n, L, R, W)
            ntested += 1
    print("Middle interval checks", ntested)


def check_misses():
    ntested = 0
    for n in range(4, 132):
        for r in range(5):
            for q in (r, r + 1):
                for f, g, s in product(range(4), range(2), range(2)):
                    W = 2 * f + 4 * g + 8 * s + (-1 if r == 0 else 7 * (r - 1))
                    L = 2 * n + q - f + g + s
                    while W < 3 * q - 2:
                        R = 2 * L + W - 3 * q
                        if not hit(range(L, R + 1)):
                            assert n & (n - 1) == 0 and g == s == 0 and r <= 1
                            assert (q, f) in ((1, 0), (2, 0), (2, 1))
                            assert W <= 1 + 2 * f
                        W += 1
                        ntested += 1
    print("Possible-miss inequalities", ntested)


if __name__ == "__main__":
    assert __debug__
    twin_check(*menus())
    check_misses()
    check_middle()
    print("All checks passed")
