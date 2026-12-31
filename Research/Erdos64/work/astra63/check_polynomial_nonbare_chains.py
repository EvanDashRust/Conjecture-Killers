"""Finite arithmetic for the polynomial nonbare chain argument."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd
from random import Random

n_cases = 0
for length in range(3, 200001):
    minimum_twice_images = 8 if length == 3 else 3 * (
        length - 1 - 100 * length // 2000)
    assert minimum_twice_images * 20 >= 42 * length
    n_cases += 1

n_packs = 0


def primitive_test(R, seq):
    sets = sorted(seq, key=max)
    sums = {0}
    for j, values in enumerate(sets):
        d = max(values)
        old = len(sums)
        sums = {x + y for x in sums for y in values}
        assert len(sums) >= old + (1 if j < R else d)
        if j + 1 == R:
            for t in range(1, R + 1):
                assert len({x % t for x in sums}) == t
    assert any(x + 1 in sums for x in sums)


rng = Random(312884)
for R in range(1, 10):
    prim = []
    for x in range(1, 1 << R):
        S = {0} | {k + 1 for k in range(R) if (x >> k) & 1}
        if gcd(*S) == 1:
            prim.append(S)
    seqs = (combinations_with_replacement(prim, 2 * R) if R <= 3 else
            (rng.choices(prim, k=2 * R) for _ in range(150)))
    for seq in seqs:
        primitive_test(R, seq)
        n_packs += 1

colors = sum(g * g for g in range(1, 2000))
assert colors < 3 * 10**9
beta = Fraction(1, 2**36)
assert beta * 4 * 6 * 10**9 < 1
assert 8 * 2**(-41) < beta / 2
assert Fraction(4 * 64, 1024) < Fraction(1, 2)
residues = 0
for g in range(1, 2000):
    odd = g // (g & -g)
    # Every relevant residue occurs among 2000 consecutive large exponents.
    allowed = {pow(2, i, g) for i in range(10001, 12001)}
    assert len(allowed) <= odd
    for i in range(1, 24):
        if (1 << i) % (g & -g):
            continue
        assert (1 << i) % g in allowed
        residues += 1

jumps = 0
for R in [4, 5, 7, 19, 137, 2000, 50000, 10**10]:
    B = 10**8 * R * R
    b = B // 2
    assert 201 * R * (400000 * R) + 200 * R < B
    assert 100 * (2 * R + 1) * R <= B
    lam = Fraction(1, 1)
    while lam > beta / (1024 * 41 * b):
        lam /= 2
    assert lam > beta / (2048 * 41 * b)
    D = 2 ** ((b // lam).bit_length() + 3)
    t = int(D * lam)
    for g in [1, 2, 3, 5, 16, 63, 80, 1000, 1999]:
        c = 1 << rng.randrange(0, R.bit_length())
        if c > R:
            c >>= 1
        # Choose a reachable residue by adjusting the exponent.
        if 2 * c % (g & -g):
            continue
        for j in range(1, g + 1):
            if (D << j) % g == (2 * c) % g:
                X = D << j
                break
        else:
            raise AssertionError("no recurring power")
        for offset in (-t + 1, 0, t - 1):
            step_count = 16 * t
            twice_y_gap = 2 * (X + offset)
            fgap = (twice_y_gap - g * step_count) // 2
            fgap -= fgap % g
            diff = X - (fgap + 2 * c)
            assert 0 <= diff <= step_count * g and diff % g == 0
            jumps += 1
print("local bounds", n_cases)
print("independent menu lists", n_packs)
print("station colors", colors)
print("residue checks", residues)
print("aligned perturbations", jumps)
