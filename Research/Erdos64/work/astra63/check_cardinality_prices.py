"""Independent integer controls for cardinality_prices.md."""
from math import ceil, floor
from random import Random
from fractions import Fraction


def two_width():
    cases = 0
    for T in range(4, 33):
        for p in range(T+1, 4*T+1):
            # Any cardinality, even a window reached only at p.
            for f in range(1, p):
                heavy = ceil((f+1)/ceil(Fraction(p, T)))
                assert heavy >= Fraction(f*T, 2*p)
                # Pair with a unit step and translate the first window.
                for offset in (0, T-1):
                    u = min(heavy, T)
                    P = {offset + (j*T)//u for j in range(u)}
                    Q = {p*21, p*21+1}
                    S = {a+b for a in P for b in Q}
                    assert max(S)-min(S) <= T and len(S) >= heavy+1
                    cases += 1
    print("price-window pair tests", cases)


def large():
    c = 0
    for F in [1, 2, 17, 1000, 2**16, 10**18]:
        for inv in (1, 3, 11, 10**3):
            gamma = Fraction(1, inv)
            tau = gamma/1000
            for j in (10, 20, 100, 1001):
                K = j*F**2*inv*1000 + j
                T = floor(tau*K/F)
                a = ceil(Fraction(128*F*K, T))
                r = 2*a
                assert T >= 8*F and T >= tau*K/(2*F)
                assert a*Fraction(T, 2*F) >= 64*K
                assert 64*K-24*T-2 > K
                assert r <= 10**6 * inv * F**2
                for H in (T+1, K, K**3, 2**700*K):
                    cap = ceil((2*K*inv+K+2*r+r*H)/(gamma*H))
                    assert cap <= 10**8 * inv**2 * F**2
                    c += 1
                epsilon = gamma / (1000*(1+inv))
                W = Fraction(K, 4)
                # C1 = inv for this control, and o(K) <= epsilon*K.
                assert (gamma*W - 2*inv*epsilon*K - 3*epsilon*K
                        - 36*F*T - 3) > 0
    print("uneven scale and small-term checks", c)


def lifts():
    # Unit companions can be much more expensive than the chosen windows.
    rng = Random(64)
    trials = 0
    for T in range(3, 20):
        for _ in range(80):
            sets = []
            for j in range(2*T):
                P = {rng.randrange(1, T+1) for _ in range(4)}
                offset = (j+1)**3 * 10**7
                Q = {offset, offset+1}
                sets.append({x+y for x in P for y in Q})
            k = sum(len(s)-1 for s in sets)
            assert k >= 2*T
            lower = sum(min(s) for s in sets)
            upper = sum(max(s) for s in sets)
            sums = {0}
            for s in sets:
                sums = {x+y for x in sums for y in s}
            best = max(sum(1 for _ in run) for bit, run in
                       groupby(range(lower, upper+1), key=sums.__contains__) if bit)
            assert best > T
            trials += 1
    print("independent actual sum ranges", trials)


if __name__ == "__main__":
    from itertools import groupby
    two_width()
    large()
    lifts()
