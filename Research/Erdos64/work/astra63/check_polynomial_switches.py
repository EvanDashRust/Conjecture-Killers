"""Check exponent inequalities and a small integer model of pooled charges."""
from fractions import Fraction as F
from math import isqrt
from random import Random
from itertools import product

scales = 0
for i,j in product(range(1,101), repeat=2):
    eps, lam = F(i,100), F(j,100)
    beta = min(eps,lam,F(1,4))/10
    cut = 1-beta
    steps = beta/2
    min_m = 1-beta/100
    save = beta/100
    t = max(1-eps,steps+cut)
    k = max(beta,steps,1-cut)
    A = max(t,2*k+F(1,2),2*k+1-lam)
    assert A <= 1-beta/2
    loss = min(eps,(1-A)/3)
    assert loss >= beta/6
    # Use the safe common upper bound n^(-beta/6) as delta.
    loss = beta/6
    assert save <= loss/2
    rank = max(2*k,1-loss/2,1-loss+loss/2,1-loss+save)
    assert rank <= 1-beta/12
    geo = max(2*k+1-lam,1-eps,(max(A,rank)+2)/3)
    assert geo <= 1-beta/36
    upper = max(2*k,geo+save)
    assert (min_m-upper)/beta >= F(7,900)
    assert steps+cut < min_m
    assert steps/3 == beta/6
    scales += 1


def cube(n):
    lo,hi = 0,1
    while hi**3 < n:
        hi *= 2
    while lo+1 < hi:
        mid=(lo+hi)//2
        if mid**3 < n:
            lo=mid
        else:
            hi=mid
    return hi

rng = Random(24375)
total = 0
for j in range(1,9):
    scale = 1 << j
    n = scale**48
    dsum = n//scale**6
    Q = scale**3
    r = isqrt(n)
    # Set A/n <= delta^3, z/n <= delta with delta=scale^-6.
    cap = n//scale**18
    for _ in range(130):
        k = rng.randint(1,scale**2)
        D = rng.randint(1,cap//(4*k*k))
        t = rng.randrange(cap//4)
        z = rng.randint(0,dsum)
        s = rng.randint(1,Q)
        A = t+k*k*(r+D)
        assert A <= cap
        # Unit coefficients here check the regrouping, not the unknown
        # constants in the analytical distance inequalities.
        U = k*k*D+z+cube(A*n*n)
        assert U <= 3*dsum
        P = k*k+n//Q+(Q+2*s+3)*U
        assert P <= 20*n//Q
        M = k*k*D+z+cube((A+P)*n*n)
        assert M <= 6*n//scale
        bill = 2*(1+s)*M+3*k*k
        assert bill <= 27*s*n//scale
        total += 1

print("exponent tests",scales)
print("normalized slack at least", F(7,900))
print("pooled integer comparisons",total)
