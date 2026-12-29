"""Local mask identities and small synthetic two-loss incidence systems."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, prod
from random import Random


def rankfactor(d):
    return d + 1 + (d % 2 == 0)


def middle(d):
    return 1 if d == 1 else d + d % 2


def capacity(d):
    return Fraction(1) if d == 1 else Fraction(d * (d // 2), d // 2 + d - 1)


def coeff(d, k):
    return Fraction(1) if d == 1 else 1 + Fraction(comb(d, 2) - 2 * k * (d - k), d // 2)


def masks(d):
    n = d + (d % 2 == 0)
    yield 0, Fraction(1, n + 1)
    for pos in combinations(range(n), (n + 1) // 2):
        mask = sum(1 << i for i in pos if i < d)
        yield mask, Fraction(n, (n + 1) * comb(n, (n + 1) // 2))


def eligible(a, B):
    for terms in product(*[list(combinations(g, 2)) + [()] for g in B]):
        deg = [0] * a
        for pair in terms:
            for x in pair:
                deg[x] += 1
        if any(deg) and sum(max(0, 3 - d) for d in deg if d) <= 2:
            return False
    return True


def check(a, B):
    ns = [[i for i, row in enumerate(B) if v in row] for v in range(a)]
    deg = list(map(len, ns))
    ux = list(map(len, B))
    target = (
        1 + sum(d % 2 == 0 for d in deg) + sum(2 if d == 4 else capacity(d) for d in ux)
    )
    ratio = Fraction(prod(map(rankfactor, deg)), prod(map(middle, ux)))
    assert target <= ratio
    second = mean = mass = 0
    for state in product(*map(masks, deg)):
        vals = [0] * len(B)
        p = Fraction(1)
        score = 1
        for i, (m, w) in enumerate(state):
            p *= w
            d = deg[i]
            if not d % 2:
                score += rankfactor(d) * (m == 0) - 1 - d + 2 * m.bit_count()
            for j, k in enumerate(ns[i]):
                vals[k] += m >> j & 1
        p *= prod(coeff(d, k) for d, k in zip(ux, vals))
        if not p:
            continue
        for d, k in zip(ux, vals):
            if d == 4:
                score += 2 * ((k == 0) - (k == 4))
            else:
                score += capacity(d) * Fraction(d - 2 * k, d)
        mass += p
        mean += p * score
        second += p * score**2
    assert mass == mean == 1 and second == target


def main():
    assert __debug__
    for d in range(1, 128):
        assert coeff(d, 0) == middle(d)
        assert all(coeff(d, k) >= 0 for k in range(d + 1))
    rng = Random(9145)
    total = 0
    four = 0
    while total < 96:
        a = rng.randrange(3, 7)
        B = [
            rng.sample(range(a), rng.randint(1, a)) for _ in range(rng.randrange(2, 6))
        ]
        if sum(map(len, B)) > 13 or len(set().union(*B)) != a or not eligible(a, B):
            continue
        check(a, B)
        total += 1
        four += int(any(len(g) == 4 for g in B))
    print("Local transform checks through arity", 127)
    print("Synthetic two-loss systems", total, "including degree four", four)


if __name__ == "__main__":
    main()
