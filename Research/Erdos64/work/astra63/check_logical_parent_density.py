"""Finite controls for LogicalParentDensity.md. Standard Python only.

Test the difference fact, adaptive choices with actual independent sums,
width absorption, the stride-four aggregation, and the end-cycle arithmetic.
These bounded examples do not check a large-packing hypothesis in a host.
"""
from itertools import combinations
from math import gcd
from random import Random


def difference_check():
    tested = 0
    worst = 0
    for A in range(6, 18):
        for n in range(A // 3 + 1, A):
            for data in combinations(range(1, A), n):
                H = data[-1] - data[0]
                C = [i - data[0] for i in data]
                # The written asymptotic proof uses these numerical conditions.
                if n - 1 < A / 4 or n <= H / 3 + 1:
                    continue
                assert gcd(*C) <= 2
                assert H >= A / 4
                shifts = {a-b for a in data for b in data}
                residues = {d % H for d in shifts}
                reachable = {0}
                for _ in range(7):
                    reachable = {(i + j) % H for i in reachable for j in residues}
                assert reachable == set(range(0, H, gcd(*C)))
                targets = set(range(2, A + 1, 2))
                actual = {0}
                for h in range(1, 19):
                    actual = {i + j for i in actual for j in shifts}
                    if targets <= actual:
                        worst = max(worst, h)
                        break
                assert targets <= actual
                tested += 1
    return tested, worst


def clipped(S, h, mask):
    return S | ((S << h) & mask) if h >= 0 else S | (S >> (-h))


def measure(S, h, mask):
    return ((S ^ (S >> h)) & (mask >> h)).bit_count()


def adaptive(rng):
    worst = 0
    steps = 0
    for trial in range(20):
        D = 32
        R = 36
        N = 128 * R
        L = (N - 2 + D // 2) // (D // 2)
        B = 8 * (2304 * L + 1) * N.bit_length() + 1
        mask = (1 << (4*N)) - 1
        classes = [(mask // 15) << i for i in range(4)]
        S = actual = 1
        base = 0
        for j in range(B):
            counts = [(S & part).bit_count() for part in classes]
            if N in counts:
                break
            T = max(min(s, N-s) for s in counts)
            A = rng.randint(D, R)
            avail = list(range(1, A))
            # Try both fixed congruence obstructions and an adaptive opponent.
            if trial % 3 == 0:
                A -= A % 4
                avail = list(range(2, A, 2))
            elif trial % 3 == 1:
                rng.shuffle(avail)
                avail = avail[:2*A//5]
            else:
                avail.sort(key=lambda y: measure(S, abs(A-2*y), mask))
                avail = avail[:2*A//5]
            assert len(avail) > A / 3
            h = max((abs(A-2*y) for y in avail),
                    key=lambda d: measure(S, d, mask))
            assert measure(S, h, mask) * 144 * L >= T
            forward = clipped(S, h, mask)
            back = clipped(S, -h, mask)
            if forward.bit_count() >= back.bit_count():
                base += (A-h) // 2
                S = forward
            else:
                base += (A+h) // 2
                S = back
            actual = (actual << ((A-h)//2)) | (actual << ((A+h)//2))
            assert (S << base) & ~actual == 0
        assert N in counts
        assert j < B
        steps += j
        worst = max(worst, j)
    return steps, worst


def arc_menu(rng, n, heavy):
    slots = [1] * n
    if heavy:
        slots[rng.randrange(n)] = heavy
    steps = rng.randint(1, n//4)
    pieces = (slots[:steps], slots[steps:])
    menus = [(sum(p), sum(1 if x == 1 else 2*x+1 for x in p)) for p in pieces]
    menus.sort()
    assert all(2*l-u <= n for l, u in menus)
    assert sum(u-l for l, u in menus) >= sum(slots) - n
    return menus


def width_check(rng):
    tested = 0
    zero_packets = 0
    R = 32
    for _ in range(2000):
        k = rng.randint(3, 12)
        menu = [arc_menu(rng, rng.randint(16, R), rng.choice((1, 11, 37, 60, 550)))
                for _ in range(k)]
        ordered = sorted(menu, key=lambda p: sum(x for x, _ in p), reverse=True)
        totals = [a+c for ((a,b),(c,d)) in ordered]
        if totals[0] >= 8*R:
            # Only a long-arc guarantee when both contacts are in a sector.
            if any(4*p[0][0] > total for p, total in zip(ordered, totals)):
                continue
            freeze = 2 if totals[1] >= 4*R else 1
            lo = sum(p[1][0] for p in ordered[:freeze])
            hi = sum(p[1][1] for p in ordered[:freeze])
            assert hi-lo >= totals[1]
            actual = ((1 << (hi-lo+1))-1) << lo
            for ((a, b), (c, d)) in ordered[freeze:]:
                actual = (actual << a) | (actual << c)
                lo += a
                hi += c
            assert actual == ((1 << (hi-lo+1))-1) << lo
            tested += 1
        else:
            increments = [c-a for ((a,b),(c,d)) in ordered]
            sums = {0}
            for inc in increments:
                sums |= {v+inc for v in sums}
            selected = 0
            while len(increments) >= 4:
                seen = {0: 0}
                total = 0
                for j, value in enumerate(increments[:4], 1):
                    total += value
                    if total % 4 in seen:
                        first = seen[total % 4]
                        change = sum(increments[first:j])
                        assert change <= 32*R and change % 4 == 0
                        selected += change
                        del increments[first:j]
                        break
                    seen[total % 4] = j
            assert selected in sums and selected % 4 == 0
            zero_packets += 1
    return tested, zero_packets


def closure(rng):
    tests = 0
    for _ in range(2000):
        s = 4*rng.randint(1, 10)
        R = 12
        common = rng.randrange(4)
        lo = hi = 0
        for _ in range(s):
            chain = 4*rng.randint(1, 400) + common
            width = 4*((chain+10*R+3)//4 + rng.randrange(10))
            turn = 4*rng.randint(1, 40)
            extra = max(0, turn-R) + rng.randrange(7)
            lo += chain + turn
            hi += chain + width + turn + (extra//4)*4
        assert lo % 4 == hi % 4 == 0
        assert hi >= 2*lo
        target = 1 << ((lo-1).bit_length())
        assert lo <= target <= hi and (target-lo) % 4 == 0
        tests += 1
    return tests


if __name__ == "__main__":
    assert __debug__
    rng = Random(4112912)
    print("difference sets and worst required number of differences", difference_check())
    print("adaptive turns checked and longest construction", adaptive(rng))
    print("large interval absorptions and zero-sum packet trials", width_check(rng))
    print("residue closures", closure(rng))
