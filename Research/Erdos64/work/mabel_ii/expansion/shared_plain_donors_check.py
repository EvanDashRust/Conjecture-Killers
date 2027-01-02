"""Run python -B shared_plain_donors_check.py with the standard library."""
from itertools import combinations, permutations, product
from math import gcd
from random import Random
from fractions import Fraction as Q

rng = Random(77057)


def five():
    tests = 0
    for donor in permutations(range(5)):
        for idx in combinations(range(5), 3):
            land = [donor[i] for i in idx]
            if land not in (sorted(land), sorted(land, reverse=True)):
                continue
            for d in range(1, 9):
                i, j, k = idx
                def move(a, b):
                    return 2*d + abs(donor[a] - donor[b]) - (b-a)
                assert move(i, j)+move(j, k)-move(i, k) == 2*d
                assert any(move(a, b) != 0 for a, b in combinations(idx, 2))
                tests += 1
    return tests


def reversal():
    tests = 0
    for i, j, k, l in combinations(range(1, 40), 4):
        a = rng.randint(2, 50)
        b = rng.randint(2, 50)
        x, y, z = k-i-a, l-j-b, j-i+l-k-a-b
        assert x+y-z == 2*(k-j)
        tests += 1
    return tests


def exclusion():
    tests = 0
    for _ in range(100):
        menu = [(rng.choice((2, 4, 6, 8, 12, 16)), set(rng.sample(range(9), 2)))
                for _ in range(19)]
        def price_set(Z):
            return [v for v, sites in menu if sites.isdisjoint(Z)]
        def divisor(Z):
            return gcd(*price_set(Z))
        Z = set()
        while True:
            improved = [a for a in range(9) if divisor(Z | {a}) > divisor(Z)]
            if not improved:
                break
            d = divisor(Z)
            Z.add(improved[0])
            assert divisor(Z) >= 2*d
        d = divisor(Z)
        assert len(Z) <= 4
        for a in range(9):
            kept = price_set(Z | {a})
            if kept:
                assert gcd(*(x//d for x in kept)) == 1
                tests += 1
    return tests


def margins():
    for t in range(100000):
        exponent = 1000+t
        assert 101 < exponent-50 < 109999
        assert exponent > exponent-50+15
    for a, b in product((Q(1, 20), Q(1, 5), Q(1)), (Q(1, 1000), Q(1, 100))):
        sigma = min(b, a/10)
        powers = [sigma/10**12]
        for _ in range(24):
            powers.insert(0, a*powers[0]/10**4)
        for i, value in enumerate(powers):
            assert a*powers[0]/10+154*sum(powers[:i]) <= a*value/2
            assert 154*sum(powers[:i])+10**9*value < sigma
    assert 101000-1200-1-2300 > 3000
    return t+1


if __name__ == "__main__":
    print("Five-contact monotone triples", five())
    print("Reversals with variable prices", reversal())
    print("Normalized residual menus", exclusion())
    print("Compared panel levels", margins())
