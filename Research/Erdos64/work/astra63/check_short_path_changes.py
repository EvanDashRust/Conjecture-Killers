"""Finite checks of change counting irrespective of reference optimality."""
from itertools import combinations
from math import gcd
from collections import Counter
from check_power_ear_count import savings


def main():
    c = Counter()
    for p in range(1, 10):
        m = 10
        pairs = [(x, y, (p,)) for x, y in combinations(range(m+1), 2)
                 if p != y-x and (p > 1 or y-x > 1)]
        for r in (2, 3):
            for sub in combinations(pairs, r):
                if len({e[0] for e in sub}) < r:
                    continue
                k = savings(m, list(sub))
                g = gcd(*k)
                w = max(k) - min(k)
                assert g > 0 and 10**5 * w >= r*g
                c["families"] += 1
                c["negative available"] += min(k) < 0
                c["both signs"] += max(k) > 0 > min(k)
                c["repeated right"] += len({e[1] for e in sub}) < r
                for (a, b, _), (x, y, _) in combinations(sub, 2):
                    if a < x < b < y:
                        h = x-a+y-b-2*p
                        assert h in k and 2*(b-x) % g == 0
                        if 4*(x-a) <= p:
                            assert 2*w >= p
                            c["short-bin rises"] += 1
                    if 2*(b-a) < g and 2*(y-x) < g:
                        assert b <= x and b-a == y-x
                        c["sub-half-modulus pairs"] += 1
    # Cases where g is large compared to the common price are rare on
    # the small paths. Add synthetic nested passive and separated systems.
    for p in range(1, 8):
        for g in (2, 4, 7, 8, 13, 24):
            n = 4
            ears = [(i, i+p+(n-i)*g, (p,)) for i in range(n)]
            k = savings(n*g+p, ears)
            assert k == {j*g for j in range(n+1)}
            c["nested"] += 1
    # A changed pair among three leaves of an arbitrary tripod.
    for t in range(1, 10):
        for a in range(1, t+1):
            for b in range(1, t+1):
                for d in range(1, t+1):
                    assert (a+b)+(b+d) != a+d
                    assert 2*max(a, b, d) >= max(a+b, b+d, a+d)
                    c["tripods"] += 1
    # A nonempty range of parity cases of (5).
    for t in range(4, 401):
        prices = {2, 3}
        q = 2
        while q <= 2*t:
            prices.update({q+1, q+2, q+4})
            q *= 2
        prices = sorted(x for x in prices if x <= 2*t)
        assert len(prices) <= 2+3*((2*t).bit_length()-1)
        for a, b in combinations(prices, 2):
            if (a+b)%2:
                assert a != b
                c["opposite parities"] += 1
    for key, val in sorted(c.items()):
        print(key, val)


if __name__ == "__main__":
    main()
