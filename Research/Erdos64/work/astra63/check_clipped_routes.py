"""Arithmetic controls only for clipped_routes and linear_rim_spans."""
from itertools import combinations
from random import Random


def absorb():
    # Test true integer translations, including the largest allowed gap.
    checked = 0
    for K in range(1, 14):
        for r in range(1, 4):
            for gaps in combinations(range(1, K+1), r):
                menu = [7]
                for g in gaps:
                    menu.append(menu[-1]+g)
                for alpha in (0, 1, 31, K**5):
                    for width in (K-1, K, K+7):
                        lifted = {a + x for a in menu
                                  for x in range(alpha, alpha+width+1)}
                        assert len(lifted) == width+1+menu[-1]-menu[0]
                        checked += 1
    print("whole-hull absorptions", checked)


def exception_constants():
    checked = 0
    for D in (1, 2, 7, 19, 10**12):  # delta = 1/D
        r = 256 * D
        for K in (3, 4, 5, 101, 2**200):
            # r/2 sets of width <= K, excess cardinality >= K/(2D).
            mass = r*K//(4*D)
            assert mass-24*K-2 >= K
            loss = 12*K*D+1
            assert 50*K*D-2*loss >= K
            for C in (1, 3, 10**6):
                for G in (2, 100, 10**21):  # gamma = 1/G
                    for H in (K+1, 2*K, K**21):
                        cap = G*(2*C*K+2*r+r*H)//H
                        assert cap <= G*(2*C+2*r)
                        assert G*(2*C*K+3*loss) <= G*(2*C+37*D)*K
                        checked += 1
    print("large and small term bounds", checked)


def shell_totals():
    # Saturate all doubling shell count bounds independently at the same r.
    # Use C2 * (r/U + 2) below K, plus c0 above K.
    rng = Random(20261230)
    checked = 0
    for _ in range(20000):
        r = rng.randrange(2, 2**rng.randrange(2, 280))
        M = r * 2**rng.randrange(270)
        K = rng.randrange(M, 129*M)
        T = rng.choice([1, r, K-1, K, K+1, rng.randrange(1, K)])
        c0, C2 = 19, 23
        U = T
        total = c0
        while U < K:
            total += C2 * (r+2*U)//U
            U *= 2
        log = 1 + (M//r).bit_length()
        C3 = c0 + 24*C2
        assert total*T <= C3*(r+T*log)
        # Substitute the tail bound at T' = C4 B and absorb its r term.
        C4 = 2*(1+C2)*C3
        B = rng.randrange(1, r+1)
        W = rng.randrange(0, r+1)
        upper = (1+C2)*(W*C4 + C3*(r+B*log*C4)) + C2*B*C4*C4
        if r*C4 <= upper:
            assert r <= 2*((1+C2)*(W+C3*B*log)+C2*C4*B)
        checked += 1
    print("doubling counts and absorption", checked)


if __name__ == "__main__":
    absorb()
    exception_constants()
    shell_totals()
