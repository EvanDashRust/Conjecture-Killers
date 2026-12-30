"""Arithmetic and private-turn identities. Not an expansion or limit certificate."""

from itertools import product
from math import gcd
from random import Random


def close_turns():
    n = 0
    for a, b, c in product(range(1, 13), repeat=3):
        if 1 not in (a, b, c):
            continue
        for d in range(1, 51):
            left = (0, a + b - d, b - a + d)
            right = (0, a + b - d, b - a - d)
            assert left[1] + left[2] == 2 * b
            assert right[1] - right[2] == 2 * a
            verify_turns(a, b, c, left, right)
            n += 1
    return n


def verify_turns(a, b, c, left, right):
    g = gcd(a, b)
    p = a + c
    assert gcd(p, g) == 1
    d = gcd(*left, *right)
    assert d > 0 and 2 * g % d == 0
    all_sums = {i + j for i in left for j in right}
    assert gcd(*all_sums) == d
    assert gcd(*all_sums, 2 * p) in (1, 2)


def one_side(a, b, c, x, y):
    # X_i, X_k, X_j and Y_i, Y_k, Y_j costs in increasing coordinates.
    (a1, a2), (b1, b2) = x, y
    via_direct = c + a + a2 + a1
    via_i = c + b + b2 + b1 + b + a
    via_k = c + b + b2 + b + a + a1
    via_ki = c + a + a2 + a + b + b1 + b + a
    gains = tuple(value - via_direct for value in [via_direct, via_i, via_k, via_ki])
    assert gains == (0, 2*b + b1 + b2 - a1 - a2, 2*b + b2 - a2,
                     2*(a+b) + b1 - a1)
    assert gains[3] - gains[1] + gains[2] == 2 * (a + b)
    return gains


def far_turns(rng):
    for _ in range(100000):
        costs = [rng.randint(1, 60) for j in range(3)]
        costs[rng.randrange(3)] = 1
        a, b, c = costs
        steps = [[2*(a+b)*rng.randint(1, 100) for j in range(2)] for k in range(4)]
        left = one_side(a, b, c, steps[0], steps[1])
        right = one_side(a, b, c, steps[2], steps[3])
        verify_turns(a, b, c, left, right)
    return 100000


def correction_checks(rng):
    for _ in range(10000):
        g = rng.randint(1, 200)
        modulus = 2 * g
        a = 2 * rng.randint(2, 200)
        b = a + modulus * rng.randint(0, 300)
        assert ((a - 2) - (b - 4)) % modulus == 2 % modulus
        p = 1 + rng.randint(0, 200) * g
        offset = 2 * rng.randint(2, 1000)
        assert {(p * (offset + 2*i)) % modulus for i in range(g)} == set(range(0, modulus, 2))
        r, s = (2 * rng.randint(2, 1000) + 1 for j in range(2))
        theta = (r + 1, s + 1, r + s)
        entries = []
        for sign, cost in zip((1, 1, -1), theta):
            t, u = sorted(rng.sample(range(1, cost), 2))
            entries += [sign * (cost - 2*d) for d in (t, u-t, cost-u)]
        assert sum(entries) == 2
    return 10000


def color_checks(rng):
    for _ in range(50000):
        U = rng.randint(1, 200)
        v = rng.randint(4, 300)
        s = rng.randint(1, 10**7)
        W = 4 * (v + 1)
        P = 1 << ((64 * (v + 1) * U - 1).bit_length())
        delta = W * s // P
        r = rng.randint(s, v * s)
        r2 = rng.randint(0, s // (16 * U))
        point = rng.randrange(W*s)
        target = point + r if point <= W*s//2 else point - r
        assert 0 <= target < W*s
        shift = rng.randint(-delta, delta)
        d = abs(target - point + shift)
        assert U * abs(d - r - r2) <= d
    return 50000


if __name__ == "__main__":
    seed = Random(9966321)
    print("near tripod configurations", close_turns())
    print("ordered slab samples", far_turns(seed))
    print("modular correction samples", correction_checks(seed))
    print("color target arithmetic", color_checks(seed))
    print("local checks only; no asymptotic or graph certification")
