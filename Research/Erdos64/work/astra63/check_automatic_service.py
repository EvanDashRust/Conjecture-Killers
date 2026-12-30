"""Small graph and accounting controls for automatic_service.md."""
from itertools import combinations, product
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from check_power_ear_count import savings


def exact_windows(c):
    for m in range(4, 10):
        intervals = [(i, j, (j-i,)) for i, j in combinations(range(m+1), 2)
                     if j-i >= 2]
        for r in range(1, 5):
            for f in combinations(intervals, r):
                cross = any(a < x < b < y for (a,b,_), (x,y,_) in combinations(f,2))
                k = savings(m, list(f))
                c["interlacing" if cross else "exact"] += 1
                assert (min(k) < 0) == cross
                if not cross:
                    assert k == {0}
                    if len({i for a,b,_ in f for i in (a,b)}) < 2*r:
                        c["common feet"] += 1
                    if r >= 2:
                        s = 1 + max(b-a for a,b,_ in f)
                        for cut in {m//2, m//3}:
                            for a, b, _ in f:
                                if a <= cut < b:
                                    assert cut-a < s and b-cut <= s


def mark_cost(c):
    # Binary ordered choices, arbitrary series children. Enumerate all
    # possible distributions of interior marks among the two sides
    # and all serial children. Upper bound for the expectation at depth d.
    @lru_cache(None)
    def split(t, d):
        if t == 0 or d == 0:
            return Fraction(0)
        return 1 + max((series(i, d-1) + series(t-i, d-1))/2
                       for i in range(t+1))

    @lru_cache(None)
    def series(t, d):
        if t == 0 or d == 0:
            return Fraction(0)
        return max([split(t, d)] + [split(i, d) + series(t-i, d)
                                    for i in range(1,t)])

    for t, d in product(range(64), range(17)):
        assert series(t, d) <= 2*t
        assert 2*series(t, d) + t <= 5*t
        c["marked cases"] += 1


def price_bounds(c):
    # Margin h per open transit. Close a loop only at
    # two different real tips and other circuits at possibly repeated tips.
    for h in range(1, 8):
        for p in range(1, 18):
            for w in range(h*p+1):
                if p == 1 and w == 0:
                    continue
                for low in range(2*p, 50):
                    lo = low + w
                    hi = 2*low + 2*h*p + w
                    assert lo >= 3 and hi >= 2*lo
                    assert lo <= 1 << (lo-1).bit_length() <= hi
                    c["priced bin circuits"] += 1
    for size in range(1, 90):
        for a in range(0, size+1):
            for served in (max(0, size-5*a), size):
                groups = (served+1)//2
                assert 2*(served+groups) >= 3*(size-5*a)
                c["service totals"] += 1


def exact_tree(c):
    for a, b, d in product(range(1, 12), repeat=3):
        u, v, w = a+b, b+d, a+d
        assert u+v-w == 2*b
        c["tripod identities"] += 1


if __name__ == "__main__":
    ctr = Counter()
    exact_windows(ctr)
    mark_cost(ctr)
    price_bounds(ctr)
    exact_tree(ctr)
    for k, v in sorted(ctr.items()):
        print(k, v)
