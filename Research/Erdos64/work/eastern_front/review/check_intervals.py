"""Independent interval hitting tests for IntervalCuts.md.

The two sites at a position have depths 1 and 2 from that vertex.
Literal 4*i+2*t+b asserts that the site of depth 1+t at i has
owner-only indicator b. Negation changes only the low bit.
"""
from itertools import combinations


def impossible(n, hits, omitted):
    reach = [1 << i for i in range(4*n)]

    def forbid_both(p, q):
        reach[p] |= 1 << (q ^ 1)
        reach[q] |= 1 << (p ^ 1)

    for i, j in combinations(range(n), 2):
        if omitted in (i, j):
            continue
        for a in range(2):
            for b in range(2):
                p, q = 4*i+2*a, 4*j+2*b
                length = j-i+2+a+b
                if length in (6, 14):
                    forbid_both(p+1, q+1)
                if length == 6 and all(h < i or j < h for h in hits):
                    forbid_both(p, q)

    # A literal and its negation entailing each other suffice.
    for k in range(4*n):
        for i in range(4*n):
            if reach[i] & (1 << k):
                reach[i] |= reach[k]
    return any((reach[p] & (1 << (p+1))) and (reach[p+1] & (1 << p))
               for p in range(0, 4*n, 2))


def check(n, routes, omission=False):
    count = 0
    for omitted in (range(n) if omission else [None]):
        for hits in combinations(range(n), routes-1):
            if not impossible(n, hits, omitted):
                raise RuntimeError((n, hits, omitted))
            count += 1
    print("positions", n, "omission", int(omission), "routes", routes, "checks", count)


if __name__ == "__main__":
    check(7, 1)
    check(12, 2)
    check(17, 3)
    check(15, 2, omission=True)
