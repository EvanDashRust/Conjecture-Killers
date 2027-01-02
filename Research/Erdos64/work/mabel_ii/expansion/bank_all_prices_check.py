"""Uniform deterministic checks for renewal in the unshifted physical frame."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(996064)
stats = Counter()


def forced():
    # A full fair ray with x allowed to disappear at either child.
    # At fixed x labels at a node are retained in neither, one or both.
    # The recursive extremum computes the largest surviving mass.
    cap = 20
    for depth in range(1, cap+1):
        weights = [1] + [0]*cap
        for j in range(depth):
            nxt = []
            for k in range(cap+1):
                pass_both = 2*weights[k]
                pass_forced = weights[max(0, k-1)]
                nxt.append(max(pass_both, pass_forced, 0))
                stats["choice counts"] += 1
            weights = nxt
        for k in range(depth+1):
            assert weights[k] * (1 << k) == (1 << depth)
    # Distinct one-site direction changes need no common extension at the two children.
    for f, a, b, z in product(range(13), range(1, 11), range(1, 12), range(13)):
        if z >= f:
            continue
        assert (f+a-z)+(f+b-z) == a+b+2*(f-z)
        stats["physical translation identities"] += 1


def reflection():
    for bits in range(14, 54):
        for _ in range(40):
            p = rng.randrange(1 << bits, 2 << bits)
            Q = 1 << ((3*p+4)//5-1).bit_length()
            assert 3*p <= 5*Q <= 6*p
            B = 8
            R = 10*B + 20
            f = (3*p+3)//4 + rng.randrange(p//100)
            m = p-f
            a0 = rng.randrange(1, m-R)
            b = rng.randrange(1, m+1)
            lo = Q-b-a0-R
            hi = Q-b-a0
            assert 6*p <= 100*lo < 100*hi <= 122*p
            for shift in range(2):
                hits = [h for h in range((lo+1)//2, hi//2+1) if h%2 == shift]
                assert len(hits) >= B
                for h in hits:
                    a = Q-b-2*h
                    assert a0 <= a <= a0+R and 0 < h < f
                stats["reflection lists"] += 1
            u = rng.randrange(1, 22)
            x = rng.randrange(f-u+1)
            group = [b for b in range(Q-a0-2*x-2*u-R-2, Q-a0-2*x+3)
                     if Q-b-a0-R <= 2*(x+u) and Q-b-a0 >= 2*x]
            assert len(group) <= 2*u+R+2
            stats["nonplain exclusions"] += 1


def movements():
    for _ in range(3000):
        lists = [sorted(set(rng.randint(1, 30) for _ in range(5)))
                 for _ in range(rng.randint(1, 5))]
        p = sum(max(L) for L in lists)+150
        a = rng.randint(1, 90)
        W = rng.randint(1, 60)
        starts = {a}
        for menu in lists:
            starts = {x+y for y in menu for x in starts}
        assert max(starts)+W <= p
        assert sum(max(L)-min(L) for L in lists) == max(starts)-min(starts)
        stats["movement sums"] += 1


def renewal():
    # Explicitly missing crossing prices, including the last admissible equality.
    for d, l, W in product(range(1, 27), range(1, 80), range(1, 11)):
        T = 1 << (d+l).bit_length()
        if d+l+W >= T:
            continue
        for p in (d+1, d+W+7, d+l+W+40, T-l+1, T-l-W-1):
            if p <= d or p+l <= T <= p+l+W:
                continue
            if p+l+W < T:
                assert l > p-2*d+W
                stats["upper tail cases"] += 1
            else:
                assert p+l > T
                lo, hi = T-l-W-1, T-l+1
                assert d <= lo < hi <= p and hi-lo == W+2
                assert all(T-z in range(l, l+W+1) for z in range(lo+1, hi))
                stats["reopened gaps"] += 1


if __name__ == "__main__":
    forced()
    reflection()
    movements()
    renewal()
    for key in sorted(stats):
        print(key, stats[key])
