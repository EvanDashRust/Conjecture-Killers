"""Arithmetic of refined_exits.md and two_level_gates.md, no floating point.

These are exact checks of the numerical inequalities in the proof. Actual
routing, independent realization and the offset comparisons are separate.
"""
from fractions import Fraction as Q
from random import Random

R = 10**9
n = 12*R+30


def count():
    # All quantities divided by U=T/R+B.
    # Coefficients of 20*T_i/R + B_i against T/R + B.
    for ratio in (0,1):
        assert 20*ratio+(1-ratio) <= 20
    assert 5*20 <= 100
    assert 4*100+20+20*Q(100, R) <= 421
    assert 5*(421+100) <= 2605
    # (1-40/R) T2 <= (8+40/R)p2 + 2B2.
    assert 8+Q(40,R) <= 9*(1-Q(40,R))
    assert 2 <= 3*(1-Q(40,R))
    assert 9*2605+3 <= 23500
    assert 20+20*Q(100,R) <= 21
    assert 5*20+5*(421+100)+23500+21 <= 27000
    assert 20+421+21 <= 500
    coef = 500+596*27000
    assert coef == 16092500
    margin = Q(1,2)-Q(coef,R)
    assert margin*2500 > 1192
    assert 27000*2500 < R
    assert margin * 34000000 > Q(1192,3)+coef
    assert 34000000+23500*(1+Q(34000000,R)) <= 35000000
    print("Counts checked with R", R, "and margin", margin)


def scales():
    # No need to construct the exponential integer C_n or F^R.
    # Check lower bounds by monotonicity, with D as the length unit.
    K = 2*R+2
    H0, H1 = 10*K, 100*K
    assert 10**9*R > 10**6*K
    G = 10**6*K
    assert G-K-1-H0 >= G//2 and 3*(G//2-K-1-H1) >= G
    assert min(G//2-K-1,G//3-K)*4 > G
    assert 2*K+2 < H0 and K+2*H0+2 < H1
    assert max(K+2*H1, 2*K+H1+2*H0, 2*K+H0+2,
               3*K+H0+H1+1) < 300*K
    assert 1200*K*4 < G
    # D_j <= 1000*K*F^(R-1). Divide by F^(R-1).
    assert 3*(2*R+1)*1000*K < 10**9*R*(6*24*n)
    assert 3*(4*R+8) <= n and 4*(2*R+3)+3 <= n
    print("Scale comparisons checked without expanding F^R")


def arithmetic():
    # Sample approximate lower powers with deviations below 150.
    # These test just the consecutive pair and triple arithmetic.
    rng = Random(64358)
    pairs = triples = 0
    base = 1 << 23
    for _ in range(40000):
        P = [base << rng.randrange(6) for _ in range(3)]
        A = [p-rng.randrange(3,150) for p in P]
        costs = [rng.randrange(1,300) for _ in range(3)]
        def passes(i, j, y):
            lower = sum(A[i:j])+y
            upper = 2*sum(A[i:j])+(j-i)+y
            return upper < 1 << (lower-1).bit_length()
        if not passes(0, 2, costs[0]):
            continue
        pairs += 1
        assert P[0] == P[1]
        if not passes(1, 3, costs[1]):
            continue
        triples += 1
        assert P[0] == P[1] == P[2] and not passes(0, 3, costs[2])
    assert pairs > triples > 0
    print("Sample passing first pair", pairs, "both pairs", triples,
          "both pairs and triple", 0)


if __name__ == '__main__':
    assert __debug__
    count()
    scales()
    arithmetic()
