"""Controls for the small positive and zero-gcd cell reductions."""
from collections import Counter
from itertools import combinations
from math import gcd

from check_live_cap import adjacencies, edges
from check_projected_turns import two_connected
from check_projected_turns import spectrum


def low_gcd():
    counts = Counter()
    for n in range(3, 7):
        V = (1 << n) - 1
        for a in adjacencies(n):
            if min(x.bit_count() for x in a) < 2:
                continue
            if any((a[i] & a[j]).bit_count() >= 2 for i, j in combinations(range(n), 2)):
                continue
            if not two_connected(a):
                continue
            if len(spectrum(a, 0, 1)) != 1:
                continue
            counts["exact_blocks"] += 1
            b = sum(1 << x for x in range(n) if a[x].bit_count() == 2)
            for i, j in combinations(range(n), 2):
                counts["live_pairs"] += 1
                free = b & ~((1 << i) | (1 << j))
                assert any(edges(a, free))
    print("Two possible live sites among exact blocks", dict(sorted(counts.items())))


def odd_shared(x, y):
    z = gcd(x, y)
    return z & (z-1) != 0


def exact_positions():
    count = Counter()
    for n in range(3, 33):
        if n & (n-1) == 0:
            continue
        def visit(i, positions):
            count["arithmetic_states"] += 1
            assert all(n-x in positions for x in positions)
            ordered = sorted(positions | {0, n})
            assert all(b-a >= 3 for a, b in zip(ordered, ordered[1:]))
            if positions:
                count["nonempty"] += 1
                count["number_with_multiple_cuts"] += int(len(positions) > 1)
            for j in range(i, n//2 + 1):
                new = positions | {j, n-j}
                if all(odd_shared(a, n-b) for a in new for b in new):
                    visit(j+1, new)
        visit(1, set())
    print("Exact mirror positions up to length 32", dict(sorted(count.items())))


def active_words():
    # In a pure two-alternative cycle the shortest allowed interval is 3.
    # Both the three-site suppression and the longer W-facing check can be
    # tested across the shared pole. 'X' is a cut or an outer pole.
    count = 0
    for n in range(6, 28):
        ring = ["X" if i % 3 == 0 else "F" for i in range(n*3)]
        for i, c in enumerate(ring):
            if c != "F":
                continue
            choices = [tuple(ring[(i+d*j) % len(ring)] for j in range(5)) for d in (-1, 1)]
            assert any(a[1] == a[3] == a[4] == "F" for a in choices)
            count += 1
    print("W facing the next or opposite paid interval", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    low_gcd()
    exact_positions()
    active_words()
