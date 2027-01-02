"""Exact balanced-price and damage descent controls. No graph search library needed."""
from functools import lru_cache
from itertools import combinations
from fractions import Fraction
from math import factorial
from random import Random


def bits(a):
    while a:
        x = a & -a
        yield x.bit_length()-1
        a ^= x


def subsets(a):
    t = a
    while t:
        yield t
        t = (t-1) & a


def analyze(ad):
    n = len(ad)
    full = (1 << n)-1
    pc = int.bit_count

    @lru_cache(None)
    def nb(a):
        v = 0
        for j in bits(a):
            v |= ad[j]
        return v & ~a

    @lru_cache(None)
    def damage(a):
        return sum(pc(ad[i] & a) < 3 for i in bits(a))

    @lru_cache(None)
    def cut(a):
        m = pc(a)
        return min((Fraction(pc(nb(t) & a), pc(t)), t)
                   for t in subsets(a) if 2*pc(t) <= m)

    @lru_cache(None)
    def matching(a, b):
        if not a or not b:
            return 0
        i = (a & -a).bit_length()-1
        r = a ^ (1 << i)
        return max([matching(r, b)] +
                   [1+matching(r, b ^ (1 << v)) for v in bits(ad[i] & b)])

    def balanced(z):
        rest = full ^ z
        while rest:
            comp = rest & -rest
            while nbr := nb(comp) & rest:
                comp |= nbr
            if 2*pc(comp) > n:
                return False
            rest ^= comp
        return True

    sigma = min(pc(z) for z in range(full+1) if balanced(z))
    mu = min(matching(t, full^t) for t in subsets(full)
             if n <= 4*pc(t) <= 3*n)
    alpha = cut(full)[0]
    assert alpha*n <= 4*(1+alpha)*mu
    assert mu <= sigma
    # Force each possible first step, and continue down a worst-expansion side.
    steps = chains = 0
    for first in subsets(full):
        if 2*pc(first) > n:
            continue
        current = full
        J = 0
        paid = 0
        D = damage(full)+1
        rate = Fraction(0)
        while 2*pc(current) > n:
            side = first if not J and current == full else cut(current)[1]
            x = pc(side)
            cover = nb(side) & current
            q = pc(cover)
            rate = max(rate, Fraction(q*pc(current), x*(D+J)))
            J += q
            current ^= side
            paid |= cover
            assert damage(current) <= damage(full)+J
            assert not (nb(full ^ current) & current & ~paid)
            if 4*pc(current) <= 3*n:
                assert mu <= pc(paid) <= J
            steps += 1
        assert balanced(paid) and sigma <= pc(paid)
        # For integer k >= rate the product bound is D 2^k(1+k/2).
        k = -(-rate.numerator//rate.denominator)
        assert 2*(D+J) <= D*(2**k)*(2+k)
        chains += 1
    return chains, steps


def main():
    rng = Random(640102)
    graphs = chains = steps = 0
    for n in range(4, 11):
        pairs = list(combinations(range(n), 2))
        for g in (range(1 << len(pairs)) if n <= 5 else
                  [rng.getrandbits(len(pairs)) for _ in range(80)]):
            ad = [0]*n
            for k, (i, j) in enumerate(pairs):
                if g >> k & 1:
                    ad[i] |= 1 << j
                    ad[j] |= 1 << i
            c, s = analyze(ad)
            graphs += 1
            chains += c
            steps += s
    print("Balanced cut, cover and damage checks:", graphs, "graphs")
    print("Descent histories and prefix checks:", chains, steps)
    # e lies between these rationals by the positive exponential series.
    lo = sum(Fraction(1, factorial(i)) for i in range(11))
    hi = lo + Fraction(12, 11*factorial(11))
    assert 2**4 * 3 < lo**4 and hi**2 < 8
    assert sum(Fraction(7, 10)**j/factorial(j) for j in range(5)) > 2
    assert Fraction(7, 10)+Fraction(1, 6) < 1
    assert 3*128 < 512
    assert hi**512 < 2**768
    for j in [50032, 50100, 60000, 100000]:
        m = 2**j
        L = (2*m-1).bit_length()
        T = 2**((j-50001)//3)//L
        if not T:
            continue
        assert m >= 2**50001 * T**3 * L**3
        for v in [m//2+1, 3*m//4, m]:
            assert v >= 2**50000 * T**3 * ((2*v-1).bit_length())**3
    print("Exponential and explicit integer budget checks passed")


if __name__ == "__main__":
    main()
