"""Exact exponent margins and a finite check of the subcell count.

The large numerical thresholds from the comparison inputs are unknown.
This checks inequalities in the argument, not the asymptotic result.
"""
from fractions import Fraction as Q
from sys import version_info


def margins(delta):
    mu = min(Q(1,20), delta/2)
    nu = min(Q(1,10**10), mu/10)
    tau = nu/10**6
    gamma = 100*tau
    # Xi(gamma) from arbitrary_return.md.
    alpha = min(Q(1,10**10), gamma/10)/10**6
    beta = alpha/20/10**6
    xi = beta/100
    a = min(tau, xi)/8
    kappa_sq = a/10000
    assert 0 < gamma < delta
    assert 2*beta < alpha/400 and (1-2*beta)*(1+alpha/400) > 1
    assert 4000*tau + 2*a + 900*tau < min(nu, mu)
    assert a + 900*tau < 1000*tau
    assert a < xi and a < 500*tau < 900*tau
    assert max(6*nu, 1-mu+nu) < 1-500*tau
    assert min(nu, delta) > a/2
    # log2(4/3)>1/4 suffices for the interval count.
    assert Q(4,3)**4 > 2 and a/16 > kappa_sq


def packing(n):
    # Exact independence number for subcell pairs at index gap n/2-3.
    # These are paths, one per congruence class modulo the gap.
    gap = n//2-3
    best = 0
    for j in range(gap):
        occupied, empty = 0, 0
        for _ in range(j, n, gap):
            occupied, empty = empty+1, max(occupied, empty)
        best += max(occupied, empty)
    assert best <= n//2+3 and 4*best <= 3*n
    # Subcells width one, 2D=n. Use both closed extremes.
    assert n//2-(gap+1) == 2 and n//2-(gap-1) == 4


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    for j in range(61):
        margins(Q(1, 10**j))
    print('61 exact rational damage exponents, 1 through 10^-60')
    for q in range(4, 19):
        packing(2**q)
    print('exact avoidance count and endpoint bounds for 2^4 through 2^18 subcells')
    print('PASS. No finite graph threshold inferred.')
