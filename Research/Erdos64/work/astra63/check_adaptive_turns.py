"""Finite arithmetic and physical-assembly checks for AdaptiveParentTurns.md.

Run with Python 3.11+ and assertions enabled. No third-party packages.
These controls do not certify the theorem for unbounded parameters.
"""
from fractions import Fraction
from itertools import product
from math import ceil
from random import Random


def plus(S, h, mask):
    return (S | (S << h)) & mask if h >= 0 else S | (S >> -h)


def variation(S, h, mask):
    h = abs(h)
    return ((S ^ (S >> h)) & (mask >> h)).bit_count()


def parameters(D, U, e):
    N = 4 * U
    F = int(e * D / 2)
    L = (N - 2 + F) // F
    B = 4 * (64 * L + 1) * N.bit_length() + 1
    P = (64 * U * B + D - 1) // D
    return N, F, L, B, P


def exhaustive_variation():
    tested = 0
    for N in range(3, 8):
        mask = (1 << (2 * N)) - 1
        even = mask // 3
        for S in range(1, mask + 1):
            sizes = (S & even).bit_count(), (S & (even << 1)).bit_count()
            if N in sizes:
                continue
            T = max(min(s, N - s) for s in sizes)
            V = [variation(S, h, mask) for h in range(2 * N)]
            for h in range(1, 2 * N):
                assert V[h] == sum((plus(S, a, mask) ^ S).bit_count()
                                   for a in (h, -h))
            for F in range(1, N):
                L = ceil((N - 1) / F)
                assert 2 * L * max(V[2:2*F+1:2]) >= T
            for p in range(-N, N+1):
                for q in range(-N, p):
                    if p - q >= 2 * N:
                        continue
                    assert V[p-q] <= 2 * (V[abs(p)] + V[abs(q)])
                    tested += 1
    return tested


def run_growth(rng, D, U, e, number):
    N, F, L, B, P = parameters(D, U, e)
    mask = (1 << (2 * N)) - 1
    even = mask // 3
    times = []
    for _ in range(number):
        S = 1
        baseline = 0
        exact = 1
        count = 0
        while (S & even) != even and (S & (even << 1)) != even << 1:
            sizes = (S & even).bit_count(), (S & (even << 1)).bit_count()
            T = max(min(s, N - s) for s in sizes)
            r = rng.randint(D, U)
            # Test every possible exit before throwing some away.
            exits = list(range(1, r))
            rng.shuffle(exits)
            exits.sort(key=lambda y: (variation(S, r - 2 * y, mask)
                                      if count % 2 == 0 else 0))
            exits = exits[:ceil((Fraction(1, 2) + e) * r) - 1]
            assert sum(min(y, r-y) <= r // 4 for y in exits) >= e * D / 4
            favorable = []
            for y in exits:
                d = min(y, r-y)
                h = r - 2 * d
                pos = plus(S, h, mask)
                neg = plus(S, -h, mask)
                if variation(S, h, mask) * 8 * L >= T:
                    best = max(pos, neg, key=int.bit_count)
                    assert (best.bit_count() - S.bit_count()) * 16 * L >= T
                    favorable.append((best.bit_count(), d, best,
                                      d if best == pos else r - d))
            assert len(favorable) >= e * D / 4
            # Stress clipped growth by choosing the least expanding allowed exit.
            _, d, S, base = min(favorable)
            baseline += base
            exact = (exact << d) | (exact << (r-d))
            assert (S << baseline) & ~exact == 0
            count += 1
            assert count < B
        times.append(count)
    return max(times)


def parity_check():
    count = 0
    # Contract each ordinary path segment to its parity. The three incident
    # contact colors at each of two branching parents remain independent.
    for data in product(range(2), repeat=9):
        a, b, c = data[:3]
        x, y, z = data[3:6]
        i, j, k = data[6:]
        parities = [(a+b+x+y+i+j) % 2, (b+c+y+z+j+k) % 2,
                    (a+c+x+z+i+k) % 2]
        assert sum(parities) % 2 == 0 and min(parities) == 0
        count += 1
    return count


def physical_check(rng):
    # Construct actual disjoint rims and connectors. Compare arithmetic
    # intervals with simple vertex-by-vertex physical witnesses.
    checked = 0
    dyadics = 0
    for _ in range(300):
        k = rng.randint(4, 9)
        sizes = [rng.randint(5, 24) for _ in range(k)]
        turns = [rng.randint(1, r-1) for r in sizes]
        lengths = [rng.randint(1, 5) for _ in sizes]
        base = sum(lengths) + sum(min(y, r-y) for r, y in zip(sizes, turns))
        sums = {base}
        for r, y in zip(sizes, turns):
            sums |= {s+abs(r-2*y) for s in sums}
        witnesses = set()
        for choices in product((1, -1), repeat=k):
            vertices = []
            for i, (r, y, sign, price) in enumerate(zip(sizes, turns, choices, lengths)):
                distance = y if sign == 1 else r-y
                vertices.extend((i, (sign * t) % r) for t in range(distance + 1))
                vertices.extend((i, -t) for t in range(1, price))
            assert len(vertices) == len(set(vertices))
            witnesses.add(len(vertices))
            checked += 1
        assert witnesses == sums
        dyadics += any(s & (s-1) == 0 for s in sums)
    return checked, dyadics


def size_check():
    count = 0
    for e in (Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)):
        for mult in (1, 2, 4):
            first = None
            for exp in range(8, 81):
                D, U = 1 << exp, mult << exp
                N, F, L, B, P = parameters(D, U, e)
                if e * D < 8 or e * D / 32 < 8 * P + 2:
                    continue
                if first is None:
                    first = exp
                for k in (4*P, 4*P+1, 5*P, 100*P):
                    J = (Fraction(k, P)+2)*B + 3
                    assert J <= Fraction(3*D*k, 64*U)
                    assert D*k - (D+2*U)*J >= Fraction(4*D*k, 5)
                    assert Fraction(D*k, 5) - Fraction(D*k, 16) - 3*U*(B+2) > 0
                    count += 1
            print(f"e={e}, U/D={mult}, m=8, first tested valid D=2^{first}")
    return count


if __name__ == "__main__":
    assert __debug__
    rng = Random(410411)
    print("signed shift comparisons", exhaustive_variation())
    print("maximum observed construction turns",
          run_growth(rng, 48, 80, Fraction(1, 4), 35))
    print("contact parity assignments", parity_check())
    print("physical assemblies and families with hits", physical_check(rng))
    print("constant checks", size_check())
