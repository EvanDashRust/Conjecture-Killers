"""Arithmetic controls for direct_star_cutoff, without evaluating the outer search."""
from fractions import Fraction
from itertools import product

assert __debug__


def budget(s, L):
    R = 100*s*(L+2)
    ell = R.bit_length()
    u = L.bit_length()
    B = s*s
    assert L >= s**10 >= 1 << 70 and R >= 1 << 71
    assert R <= L**2 and L-2 >= 1000*ell
    assert L > B*B
    # Endpoint inequalities for the logarithms of the discarded volumes.
    assert (1+325*ell)*2+3 < 1400*u
    assert (5600*u)**2 < L
    assert 654*ell < L//4
    assert B+3 <= L
    assert s > 4*(2*s**4).bit_length()
    assert L > (5000*s*ell)**2
    assert 1000*s*ell < R**75
    assert 20*R**402+2*R**400+R**325 <= R**404
    # Excess absorption, anchors, bad links.
    assert 4000*s*ell < L-1
    C = 1+B*((B+1).bit_length()-1)
    assert C <= s**3
    assert 1+Fraction(2000*s*s*ell, s**5) <= 2500*s*s*ell
    assert (5000*s*s*ell*1000).bit_length()+L//2+1 < L-2
    assert (10000*s**5*ell*1000).bit_length()+L//2 < L-2
    assert C.bit_length()+650*ell < L//2
    assert R**2 > 10000*s**5*ell
    assert Fraction(20000*s**4*ell, L-1)+Fraction(4,s*s)<Fraction(1,1000)
    assert R**995-1-(B+3)*R**650 > 4*R**335*(B+3)**3
    assert 2*B+3+54*ell < L-2
    # Loss from the order comparison at a candidate's equality point.
    assert s**5 > s*s+3 and Fraction(1,s**5)+Fraction(1,s) <= Fraction(2,s)


def repeat():
    # Small formal controls of the contact charge with all old damage counts
    # allowed to differ. No inference that the sets meet a dyadic test.
    n = 0
    for p in range(1,7):
        for levels in product(range(p+1), repeat=p):
            cost = sum(levels)+2*p+p
            assert cost == sum(d+3 for d in levels)
            assert cost <= p*(max(levels)+3)
            n += 1
    return n


if __name__ == '__main__':
    count = 0
    for s in [128,129,255,259,511,512,1000,1024,1<<20,1<<52,1<<240]:
        for L in [s**10,s**10+3,s**16,1 << ((s**10).bit_length()+200)]:
            budget(s,L)
            count += 1
    print('normalized size and matching budgets',count)
    print('unequal inherited-charge assignments', repeat())
    print('PASS accounting only; no M, N or outer search value computed.')
