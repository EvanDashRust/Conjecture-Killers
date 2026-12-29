"""Finite path-rule and incidence controls for mixed_factor_holes.md."""
from itertools import combinations


def run(bits, a, b):
    return (bits >> a) & ((1 << (b-a))-1)


def next_ok(bits, m, i):
    return i+7 <= m and run(bits, i, i+7) == 127


def prev_ok(bits, i):
    return 7 <= i and run(bits, i-7, i) == 127


def valid(m, bits, bad, forward=False):
    return (all(0 < i < m and (prev_ok(bits, i) or
                not forward and next_ok(bits, m, i)) for i in bad)
            and all(y-x >= 7 and any(next_ok(bits, y, k) for k in range(x, y-6))
                    for x, y in zip(bad, bad[1:])))


def choices(incidences, site_type):
    if site_type == 'T':
        return list(combinations(incidences, 2))
    if site_type == 'P':
        return [(i, j) for i, j in combinations(incidences, 2) if (i-j)%5 in (1, 4)]
    return [(i, j) for i, j in combinations(incidences, 2) if i%2 != j%2]


def sockets():
    total = 0
    for t, n in zip("TPU", (3, 5, 4)):
        for missing in range(n):
            live = sorted(set(range(n))-{missing})
            turns = choices(live, t)
            assert turns
            # End sites of T or F,J turns cannot coincide in the quotient.
            # At P exhaust all partitions of its four live sockets.
            if t != 'P':
                continue
            from itertools import product
            for labels in product(range(4), repeat=4):
                y = dict(zip(live, labels))
                if any((i-j)%5 in (2, 3) and y[i] == y[j]
                       for i, j in combinations(live, 2)):
                    continue
                assert any(y[i] != y[j] for i, j in turns)
                total += 1
    print("one-hole P label assignments", total)


def path(n, bits):
    # Edge k runs from k to k+1. One bit marks a seam of two P sites.
    choices = [i for i in range(1, n) if prev_ok(bits, i) or next_ok(bits, n, i)]
    rr = int(f"{bits:0{n}b}"[::-1], 2)
    for k in range(1, n//7+2):
        for bad in combinations(choices, k):
            if not valid(n, bits, bad):
                continue
            counts[0] += 1
            reverse = [n-i for i in reversed(bad)]
            assert valid(n, rr, reverse)
            # Every old bad turn in any suffix has at least one counted seam.
            # With exactly one counted seam, it is the first internal turn.
            for s in bad:
                for p in range(s):
                    w = (bits >> p).bit_count()
                    assert w >= 1
                    if w == 1:
                        assert s == p+1

            if valid(n, bits, bad, forward=True):
                counts[1] += 1
                # After pendant extension and reversal, X is now penultimate
                # and Y second. Neither has an immediately preceding bad turn.
                assert n-2 not in reverse and 0 not in reverse
            # Rotation at the last bad turn, on a pure P tail.
            s = bad[-1]
            if run(bits, s, n) == (1 << (n-s))-1:
                assert valid(n, bits, bad[:-1])
                for x in range(1, n):
                    if x-1 in bad:
                        continue
                    y = x if x <= s else s+1+(n-x)
                    assert y < n and y-1 not in bad[:-1]
                counts[2] += 1
            if prev_ok(bits, n) and s <= n-7:
                assert valid(n+1, bits, bad+(n,))
                assert valid(n+1, bits | (1 << n), bad+(n,))
                counts[3] += 1


sockets()
counts = [0]*4
for n in range(2, 17):
    for bits in range(1 << n):
        path(n, bits)
for n in range(17, 25):
    target = (1 << n)-1
    # Full runs and pairs of zeroes with longer histories.
    for missing in [()] + [(x,) for x in range(n)] + list(combinations(range(n), 2)):
        path(n, target-sum(1 << x for x in missing))
print("reversible, forward, last-turn rotations, legal extensions", *counts)
for size in (3, 5):
    assert all(min(k, size-k) <= 2 for k in range(1, size))
print("partial polygon deficits checked")
