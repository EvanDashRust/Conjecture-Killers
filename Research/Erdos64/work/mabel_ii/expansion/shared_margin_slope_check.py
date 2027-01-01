"""Arithmetic implications for the finite slope construction.

Variables such as b0 and Z are chosen independently to test the inequalities.
This check does not evaluate the large cutoffs or find a numerical slope.
"""
from collections import Counter
from fractions import Fraction as F
from random import Random

rng = Random(201084)
counts = Counter()


def scale(a, D, b0, Z):
    t = F(59, 20)
    W = 3+3*(D+3)
    R = 10**4*(a+1)**2*(W+4)
    P = 10**8*R**8
    L = 100*P
    K = 100*P*(b0+1)
    M = 10**5*(D+4)*(a+1)**2*(K+Z+b0+1)
    omega = F(1, M)
    upper_delta = 4*omega
    assert omega*b0 <= (3-t)/2
    assert (L-t)/8 > P
    assert 2*omega/(1-omega) < upper_delta
    assert (D+2)*upper_delta*K < 1
    assert W+3*P*(1+b0) <= K
    assert (F(7,8)*M-P)/(2+upper_delta) > F(2,5)*M
    assert max(2*K, 1+Z) < F(1,20)*M
    assert F(7,8)*M > Z
    assert M > 3*P*(b0+1)
    n = 5*(a+1)**2
    assert n*upper_delta < 1
    raw = (2*W+2+(n+4)*upper_delta)/(1-n*upper_delta)
    assert raw <= 5*(W+2)
    assert n*(1+raw) <= R
    assert upper_delta < F(1,20)
    assert F(59,20)-1-2*upper_delta >= F(18,10)
    counts["selection_rows"] += 1


def labels(a, e):
    C = 10**5*(a+1)**2
    Q = (C+2)*(1+e)
    W = e+3
    # Both sides may each use a distinct median-block estimate.
    fixed = e+2*(e+8+200*(a+1)**2*(W+1))
    assert fixed <= C*(1+e)
    assert 100*(a+1)**2*(W+1)+3*W+2 <= 200*(a+1)**2*(W+1)
    k = rng.randint(0, 20)
    d = [rng.randint(1, 10**9) for _ in range(k)]
    q = [rng.randint(3, 10**4) for _ in range(k)]
    charge = sum(x-1 for x in q)
    c = charge+2-e
    assert abs(c) <= C*(1+e)
    assert charge <= Q and k <= Q and all(x <= Q for x in q)
    wstar = max([1]+[2*x+y for x,y in zip(d,q)])
    H = 10*(C*(1+e)+Q*(wstar+1)+e+1)
    high = c+sum(1+2*x+y for x,y in zip(d,q))
    assert high-2*(c+sum(x+1 for x in d))+2 == e
    assert 2*high <= H
    counts["translation_rows"] += 1


if __name__ == "__main__":
    assert __debug__
    for _ in range(1200):
        a = rng.randint(2, 10**12)
        D = rng.randint(1, 10**15)
        scale(a, D, rng.randint(10,10**75), rng.randint(1,10**70))
        labels(a, rng.randint(0, 10**9))
    for key, value in sorted(counts.items()):
        print(key, value)
    print("PASS. Arithmetic parameters only. No value of a, D or the final slope computed.")
