"""Finite controls for the high-price star barrier.

Small explicit masks at k=2 replace the very large existence theorem.
Only a sample of period classes and events is materialized.
"""
from random import Random
from itertools import combinations_with_replacement
from math import gcd

rng = Random(10002026)
q, h = 4096, 2187
Q, n, r = q * h, 10 * q * h, 2


def runs(mod, length):
    # Choose one of each nontrivial +/- pair in runs of common sign.
    for _ in range(100):
        signs = [rng.choice((-1, 1)) for _ in range(mod // length + 1)]
        E = {(j * signs[j // (2 * length)]) % mod
             for j in range(1, (mod + 1) // 2)}
        assert not (E & {(-a) % mod for a in E})
        starts = {u for u in E if all((u + j) % mod in E for j in range(length))}
        table = []
        for i in range(mod):
            left = next((a for a in starts if (a + 2 * i) % mod in starts), None)
            if left is None:
                break
            table.append([(left + i + j) % mod for j in range(length)])
        if len(table) == mod:
            for i, vals in enumerate(table):
                assert all((a + d * i) % mod in E for d in (-1, 1) for a in vals)
            return E, table
    raise RuntimeError("no finite mask")


small, I = runs(q, 32)
odd, J = runs(h, 16)
print("all classes have shift intervals", q, h, "period", Q)
assert len({pow(2, j, h) for j in range(2 * h // 3)}) == 2 * h // 3
pos = [0, 1, 2, q, h, 127]
last = 35
types = []
shifts = []


def power(residue):
    global last
    assert gcd(residue, h) == 1
    last += 12
    while pow(2, last, h) != residue % h:
        last += 1
    return 1 << last


for i in pos:
    val = next(x for x in J[i % h][r:-r] if gcd(x, h) == 1)
    P = power(val)
    types.append((i, P, r))
for i, j in combinations_with_replacement(pos, 2):
    for b in range(-r, r + 1):
        if b > 0 and b % Q in {(i - j) % Q, (j - i) % Q}:
            continue
        x, y = next((x, y) for x in J[i % h] for y in J[j % h]
                    if (x + y + b) % 3)
        P = power(x + y + b)
        a = P * 3 // 8
        a += (x - a) % h
        c = P - b - a
        assert a % h == x and c % h == y and a + c + b == P
        types.extend(((i, a, 0), (j, c, 0)))
        shifts.append((i, j, b))

print("sample position classes, forced pair events, special types",
      len(pos), len(shifts), len(types))
for i, a, width in types:
    for z in range(-width, width + 1):
        assert (a + z + i) % h in odd
        assert (a + z - i) % h in odd


def is_power(x):
    return x > 0 and not (x & (x - 1))


count = 0
for (i, a, da), (j, b, db) in combinations_with_replacement(types, 2):
    for k in range(-3, 4):
        dist = abs(i - j + k * Q)
        if not dist:
            continue
        for z in range(-da - db, da + db + 1):
            assert not is_power(a + b + z + dist)
            count += 1
print("separate special-block endpoint comparisons", count)

centers = set()
count = 0
for i, a, da in types:
    for u in {a.bit_length(), a.bit_length() + 1, last + 2}:
        centers.add((1 << u) - a)
    for j in pos:
        blocked = {(sign * (i - j) - a + z) % q for sign in (-1, 1)
                   for z in range(-r, r + 1)}
        left = [v for v in I[j % q] if v not in blocked]
        assert len(left) >= len(I[j % q]) - 4 * r - 2
        start = next(v for v in left if all(
            (v + z) % q in left for z in range(r)))
        start2 = J[j % h][0]
        common = start + q * (((start2 - start) * pow(q, -1, h)) % h)
        assert all((common + z) % q in left and
                   (common + z) % h in J[j % h] for z in range(r))
        for k in range(-3, 4):
            dist = abs(i - j + k * Q)
            for z in range(-da, da + 1):
                assert ((-a - z - dist) % q) in blocked
                count += 1
cc = sorted(centers)
assert all(b - a > 10 * n for a, b in zip(cc, cc[1:]))
print("ordinary mixed forbidden-price deletions", count)
print("well-separated sampled window centers", len(cc))
