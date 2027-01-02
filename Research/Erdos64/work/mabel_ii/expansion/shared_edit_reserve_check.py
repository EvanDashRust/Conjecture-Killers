"""Numerical checks for the protected bounded-gcd reserve."""
from fractions import Fraction as F
from random import Random
from math import gcd

rng = Random(75231)


def margins():
    tests = 0
    for i in range(1,40):
        chi = F(i,480)
        assert chi<1/F(12)
        assert (F(1,3)-chi)*12*chi>2*chi
        assert 7*chi<10*chi
        assert 10*chi-chi>2*chi
        for j in range(1,20):
            nu = chi*F(j,20)
            assert nu<7*chi
            assert nu-10*chi<0
            tests += 1
    B=10**6
    assert 30*B+1<180*B
    assert 180*B-7*B>10*B
    assert 3*B<4*B<6*B
    assert 10**10-200*B-10>4*B
    return tests


def residues():
    tested = 0
    for g in range(1,32):
        for d in range(1,g+1):
            for _ in range(20):
                scales = [rng.randint(1,5) for t in range(20)]
                S = {0}
                for size in scales:
                    S = {x+d*y for x in S for y in range(size+1)}
                gap = rng.randint(0,d+1)
                a = rng.randint(1,2*g)
                c = rng.randint(1,2*g)
                candidates = [v for v in S if v>=2*g and v<=max(S)-2*g]
                for v in candidates[:5]:
                    N=v+gap
                    feasible = [u for u in range(c-a,c-a+g) if (N+u)%d==0]
                    assert feasible
                    if 0<=N+feasible[0]<=max(S):
                        assert N+feasible[0] in S
                        tested += 1
    return tested


def gcd_changes():
    for _ in range(500):
        h = rng.randint(1,12)
        S = {0}
        expected = 0
        for i in range(rng.randint(1,16)):
            d = rng.randint(1,h)
            expected = gcd(expected,d)
            a = rng.randint(0,50)
            S = {x+y for x in S for y in (a,a+d,a+4*d)}
        assert gcd(*(x-min(S) for x in S))==expected<=h
    return 500


if __name__=="__main__":
    print("Activation and edit margins",margins())
    print("Final residue corrections",residues())
    print("Independent movement sums",gcd_changes())
