"""Integer controls for nested_cost.md. No actual minimum assumed."""
from fractions import Fraction
from random import Random


def power_up(z):
    t = 1
    while t < z:
        t *= 2
    return t


def subdivision(D, m):
    lam = power_up(Fraction(2*D, m)).bit_length()-1
    q = power_up(max(16, lam))
    beta = Fraction((q+2)//3, q)
    assert 0 < beta < Fraction(1, 2)
    U = Fraction(D)
    levels = []
    while 2*U > m:
        levels.append(U)
        U *= beta
    J = len(levels)
    for U in levels:
        R = power_up(1024*q*J*U/m)
        assert R % q == 0 and R >= 512*q*J
        assert 32*q*U/R <= Fraction(m, 32*J)
    assert 2*U*beta <= m
    return J


def main():
    rng = Random(749203)
    pairs = 0
    for n in range(1, 48):
        for a in range(n+1):
            bits = 1
            for j in range(n):
                bits |= bits << (1 if j < a else 2)
            for t in range(0, n+2, 2):
                if t <= n or (n+1 >= 4 and 8*abs(2*t-n) <= 2*(n+1)):
                    assert (bits >> t) & 1
                    pairs += 1
    masks = 0
    for q in range(1, 18):
        best = 0
        for x in range(1 << q):
            if x & ((x << 1) | (x << 2)):
                continue
            masks += 1
            best = max(best, x.bit_count())
        assert best == (q+2)//3
    ne = 0
    for _ in range(30000):
        b = rng.randrange(1, 257)
        t = power_up(b+1) << rng.randrange(5)
        v = rng.randrange(32*t, 50*t)
        P = 256*t << rng.randrange(7)
        a, c = (rng.randint(1, b) for j in range(2))
        # Twice the displacement on the shifted axis, rank v.
        yy = 2*P + rng.randrange(-2*t+1, 2*t)
        if (yy-v) % 2:
            continue
        base = (yy-v)//2 + a+c
        if base % 2:
            continue
        assert abs(2*base+v-1-2*P)*4 <= v
        assert P-base in range(0, v, 2)
        ne += 1
    rounds = 0
    for j in range(1, 251):
        for h in sorted({0, j//3, j//2, j-1, j}):
            rounds += subdivision(1 << j, 1 << h)
    print("even increment checks", pairs)
    print("admissible bin masks", masks)
    print("same child collisions", ne)
    print("subdivision rounds", rounds)
    print("finite arithmetic passed")


if __name__ == "__main__":
    main()
