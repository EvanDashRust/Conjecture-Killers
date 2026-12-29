"""Bounded checks of ShortRimQuotients.md and the finite-menu tail.

Python 3.11+, no third-party packages. These do not certify any underlying
unbounded graph theorem. Run with assertions.
"""
from itertools import combinations, permutations, product
from math import gcd
from random import Random


def marks():
    total = half = 0
    for r in range(3, 27):
        if r == 4:
            continue

        def independent(i, mask):
            if i == r:
                if mask & 3 & (mask >> (r-2)):
                    return
                yield mask
                return
            yield from independent(i + 1, mask)
            if i < 2 or not (mask >> (i-2)) & 1:
                yield from independent(i + 1, mask | 1 << i)

        for mask in independent(0, 0):
            assert mask.bit_count() * 2 <= r
            if mask.bit_count() * 2 == r:
                assert r % 4 == 0
                half += 1
            valid = {i for i in range(r) if not (mask >> i) & 1}
            assert len(valid) >= 3 or r == 3
            d = (r - 1)//2
            assert any((i+d) % r in valid for i in valid)
            assert r - 2*d in (1, 2)
            total += 1
    return total, half


def triangles():
    count = 0
    # Two outside spokes and two joining seams. Zero is the bare option.
    for seams in product(range(21), repeat=4):
        lo = sum(x or 1 for x in seams)
        hi = sum(2*x+1 if x else 1 for x in seams)
        possibilities = [(lo+i, hi+i) for i in range(3, 7)]
        assert any(1 << (a-1).bit_length() <= b for a, b in possibilities)
        count += 1
    return count


def parity(rng):
    checked = circuits = 0
    for _ in range(3000):
        n = 6
        bits = [rng.randrange(2) for _ in range(n)]
        x = {(i,j): rng.randrange(1, 1000)
             for i, j in permutations(range(n), 2)}
        cost = {e: rng.randrange(1, 1000) for e in combinations(range(n), 2)}
        kept = set()
        for (i,j), weight in cost.items():
            if (weight + x[i,j] + x[j,i] + bits[i] + bits[j]) % 2 == 0:
                kept.add((i,j))
        for k in (3, 4, 5, 6):
            for v in combinations(range(n), k):
                edges = [tuple(sorted((v[i-1], v[i]))) for i in range(k)]
                checked += 1
                if any(e not in kept for e in edges):
                    continue
                # Actual turn lengths for trees which are stars of paths.
                turns = sum(abs(x[v[i],v[i-1]] + x[v[i],v[(i+1)%k]])
                            for i in range(k))
                assert (turns + sum(cost[e] for e in edges)) % 2 == 0
                circuits += 1
    return checked, circuits


def menu_tail():
    checked = 0
    for r in range(1, 5):
        for prices in combinations(range(1, 18), r):
            d = gcd(*prices)
            if d & (d - 1):
                continue
            for u in range(1, 32, 2):
                reached = {0}
                for _ in range(u-1):
                    reached |= {(z+a)%u for z in reached for a in prices}
                    if len(reached) == u:
                        break
                assert len(reached) == u
                checked += 1
    return checked


def constants():
    count = 0
    for rho in range(1, 130):
        for B in range(3, 40):
            M = 8*(rho+B+3)
            k0 = 161*M
            b = 200*M*k0
            a = 100*b*b
            for p in (4, 5, 19, 10**10):
                T = 8*M*p
                assert 2*M*p+6*rho <= 4*M*p
                assert k0*p > 5*T
                assert b*p > 4*k0*T
                assert 9*(a*(a-1)//2)*(2*b)**3 < b*a**3
                count += 1
    return count


if __name__ == "__main__":
    assert __debug__
    print("admissible rim marks, equal-half cases", marks())
    print("three-triangle route menus", triangles())
    print("projected cycles and retained even lifts", parity(Random(29064)))
    print("finite-menu additive tails", menu_tail())
    print("balanced-system constants", constants())
