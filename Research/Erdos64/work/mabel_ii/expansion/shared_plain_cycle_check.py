"""Run python -B shared_plain_cycle_check.py with the standard library."""

from fractions import Fraction as Q
from math import gcd
from random import Random

rng = Random(752011)


def cuts():
    tests = 0
    for m in (300, 501, 1024, 3103):
        for w in range(12, 100, 5):
            u = w//5
            ends = range(0, m, w)
            for x in range(m):
                if x >= m//w*w:
                    continue
                if min(x % w, w-x % w) <= u+1:
                    continue
                for y in (x-u, x+u, x+1, x-1):
                    y %= m
                    assert min(abs(x-y), m-abs(x-y)) <= u
                    assert y//w == x//w and y not in ends
                    tests += 1
    return tests


def rates():
    tests = 0
    for j in range(1, 64):
        for sigma in (Q(1, 1000), Q(1, 20), Q(1, 4)):
            chi = sigma/(2000*(j+1))
            assert (1-9*chi)**j >= 1-9*j*chi
            assert 9*j*chi < sigma/2
            assert 7*chi-sigma/2 < 0
            assert chi/2-sigma/2 < -2*chi
            tests += 1
    return tests


def divisors():
    tests = 0
    for _ in range(10000):
        step = rng.randrange(1, 40)
        menu = sorted(step*x for x in rng.sample(range(1, 300), rng.randrange(2, 90)))
        d = gcd(*(x-menu[0] for x in menu))
        assert d*(len(menu)-1) <= menu[-1]
        tests += 1
    return tests


if __name__ == "__main__":
    print("Short spans at interior sites", cuts())
    print("Density recursion margins", rates())
    print("Menu diameter and gcd comparisons", divisors())
