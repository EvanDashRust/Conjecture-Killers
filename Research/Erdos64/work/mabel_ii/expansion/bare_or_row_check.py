"""Exact arithmetic for the mixed maximizing tree and the final run charge."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(640157)
counts = Counter()


def run():
    for _ in range(4000):
        gamma = F(1, rng.randint(1, 60))
        eta = gamma/8
        theta = eps = eta/8
        a, b, m = (rng.randint(0, 4000) for j in range(3))
        m += 1
        U = rng.randint(0, 100000)
        A = 2*a+rng.randint(0, 10000)
        big = b*rng.randint(1, 100000)
        j = U+rng.randint(0, 2*(a+b+m-1))
        p = A+big+j
        r = (1+eta)*big+(1+gamma)*A+2*a-theta*p
        target = (1+eta-theta)*p-(1+eta)*(U+2*m+2*b)
        assert r >= target
        if r < (1+eps)*p:
            assert (1+eta)*(U+2*m+2*b) > 3*eta*p/4
            counts["positive charges"] += 1
        counts["tree bills"] += 1
    for t in range(512, 50001):
        # t stands for theta*p. The exterior is at most t/16.
        power = 1 << ((t-1).bit_length()-2)
        assert t <= 4*power and 2*power <= t
        assert 8*(power-2*(t//16)) >= t
        counts["reflected intervals"] += 1
        # t now stands for an uninterrupted run size.
        S = 1 << (t.bit_length()-6)
        assert S >= 8 and 32*S <= t <= 64*S
        h = (t-8*S-6+13)//14
        assert h*20 >= t
        assert h*S*1280 >= t*t
        counts["run charges"] += 1


def cover_charge():
    for n in range(1, 16):
        for cuts in product((False, True), repeat=n-1):
            groups = [1]
            for cut in cuts:
                if cut:
                    groups.append(1)
                else:
                    groups[-1] += 1
            covered = lower = 0
            for g, k in enumerate(sorted(groups, reverse=True), 1):
                covered += k
                lower += (2*k-1)*k
                assert lower*g >= covered*covered
                if covered*2 >= n:
                    assert 4*g*lower >= n*n
                    counts["parity block cover charges"] += 1
    for mask in range(1, 1 << 12):
        S = [j for j in range(12) if mask >> j & 1]
        for offset in (0, 1):
            A = {i+offset+j for i in S for j in (0, 1)}
            assert 2*len({x for x in A if x % 2}) >= len(S)
            counts["unit pair odd shifts"] += 1


def cut_intervals():
    # The spacing and trimming part of (3), both sides of the same cut.
    r = Random(641174)
    for length in range(16, 101):
        Q = 1 << (length.bit_length()-2)
        assert length/4 <= Q <= length/2
        for _ in range(9):
            extra = [0 if r.random() > .08 else r.randrange(1, 8)
                     for _ in range(length-1)]
            x = [0]
            for d in extra:
                x.append(x[-1]+2+d)
            H = r.randrange(1, 6)
            b = r.randrange(0, 4)
            missing = set(r.sample(range(length), b))
            i = r.randrange((length+2)//3, 2*length//3+1)
            for origins in ([x[i]-x[j] for j in range(i) if j not in missing],
                            [x[j]-x[i] for j in range(i, length) if j not in missing]):
                for u in range(Q+1):
                    for v in range(u, Q+1):
                        count = sum(u <= s <= v-H for s in origins)
                        assert 2*(count+sum(extra)+b+H+4) >= v-u+1
                        counts["cut interval charges"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
    cover_charge()
    cut_intervals()
    for key in sorted(counts):
        print(key, counts[key])
