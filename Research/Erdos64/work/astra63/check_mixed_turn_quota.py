"""Finite arithmetic controls for mixed_turn_quota.md.
Run with Python 3.10+ and assertions enabled.
"""

from fractions import Fraction as F
from itertools import product
from random import Random


def threshold():
    cases = 0
    for B in (*range(2, 512), *(1 << i for i in range(1, 110))):
        G = 10**50 * B**8
        r = G // (10**6 * B)
        j0 = (G // 2 - 1).bit_length()
        lam = F(1, 10**6 * B * B)
        eps = F(1, 10**6 * B)
        K = 10**8 * B**3
        # Exact convergent sum of passive charges.
        charge = 260 * B * 400 * F(4 * 10**22 * B**4 * (j0 + 2) + 20, 1 << (j0 - 1))
        assert charge < F(1, 1000)
        assert charge + lam + F(3, 8) < F(38, 100)
        for j in (j0, j0 + 1, j0 + 10, j0 + 256):
            t = 1 << j
            L = 10**16 * B**4 * (j + 1)
            N = 1000 * L
            H = 1000 * N
            D = t // (256 * B)
            dense = lam * t / 32
            assert 400 * (4 * H + 20) <= F(15, 1000) * dense
            assert (D + 2 * t * B * lam) <= F(1001, 1000) * D
            assert F(36, 100) >= F(359, 1000) * F(1001, 1000)
            assert F(D, 3) + 2 < F(34, 100) * D
            assert 6 * eps * D + 96 * eps * t + 8 < F(34, 100) * D
            assert F(19, 1000) * 8 * eps * eps >= F(1, 10**13 * B * B)
            assert L // (10**14 * B**2) > 3 * (j + 3)
            assert K * lam * t / 2 - 5 >= 8 * B * t
            ub = N * t // 8 + 100 * B * t
            assert (
                N * t // 32 + (N + 2) * t // 128 + 40 * B * t + (2 * N + 22) * B * r
                <= ub
            )
            assert F(9 * t, 10) * (N - K - 6) >= ub + 2 * B * t * (K + 3)
            M = 3 * t * L
            assert N - K - 3 >= 12 * L
            lower = F(9 * t, 10) * (N - K - 3) - 18 * t - 24 * t * L
            assert lower >= max(20 * M, ub + 24 * M)
            # Additional path-scale tests (mixed_path_concentration.md).
            s = 4 * j
            b = 1 << s
            bound = 10**90 * B**14 * (s + 1) ** 2
            assert b >= bound
            early = 10**34 * B**4 * (s + 1) * F(b, bound)
            assert early <= F(15, 1000) * lam * b / 64
            assert early * 540 * B * 3 * s / b <= F(1, 10**6)
            late = 5 * 10**32 * B**4 * b * F(2 * s + 3, 1 << (2 * s))
            assert late <= F(15, 1000) * lam / 32
            assert late * 260 * B < F(1, 10**6)
            cases += 1
    print("threshold combinations", cases)


def tree_coordinates(rng):
    cases = 0
    for _ in range(1000):
        n = rng.randrange(4, 28)
        # Rooted three-arm trees. A zero leg permits a seam at the root.
        legs = [
            (rng.randrange(6), rng.randrange(6), rng.randrange(6))
            if rng.randrange(3) == 0
            else (0, 0, rng.randrange(6))
            for i in range(n)
        ]
        p = [1 + a + b for a, b, _ in legs]
        A = sum(p)
        for i, (a, b, c) in enumerate(legs):
            for j in range(i + 1, n):
                d, e, f = legs[j]
                if a + b + d + e:
                    continue
                # Bare polygon contacts with possibly long third branches.
                delta = sum(p[i:j])
                short = 1 + b + c + sum(p[i + 1 : j]) + 1 + d + f
                long = 1 + a + c + sum(p[j + 1 :]) + sum(p[:i]) + 1 + e + f
                assert short == delta + 1 + c + f and long - short == A - 2 * delta
                cases += 1
    print("common-contact passage formulas", cases)


def extract(seq):
    seq = list(seq)
    groups = []
    while len(seq) >= 4:
        pref = {0: 0}
        total = 0
        for i, v in enumerate(seq[:4], 1):
            total = (total + v) % 4
            if total in pref:
                j = pref[total]
                groups.append(seq[j:i])
                del seq[j:i]
                break
            pref[total] = i
    return groups, seq


def dense_adjustment(rng):
    count = 0
    for residues in product(range(4), repeat=7):
        groups, left = extract(residues)
        assert len(left) <= 3 and all(
            0 < len(g) <= 4 and sum(g) % 4 == 0 for g in groups
        )
        assert sum(map(len, groups)) + len(left) == len(residues)
        count += 1
    print("grouping residues", count)
    for _ in range(1000):
        small = [rng.randint(1, 2) for _ in range(136)]
        ones = small.count(1)
        twos = small.count(2)
        width = 4 * (ones // 4 + twos // 2)
        assert width >= sum(small) - 5 and width >= 128
        large = [rng.randint(1, 32) for _ in range(32)]
        groups, left = extract(large)
        bits = 1
        total = 0
        for v in small + large:
            bits |= bits << v
        for group in groups:
            assert sum(group) <= 128
            total += sum(group)
        assert all(bits >> n & 1 for n in range(0, width + total + 1, 4))
    print("dense reserve interval checks", 1000)


if __name__ == "__main__":
    threshold()
    rng = Random(865213)
    tree_coordinates(rng)
    dense_adjustment(rng)
