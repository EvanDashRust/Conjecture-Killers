"""Arithmetic controls for complementary_digits.md. No realizability test."""

from itertools import product


def has_power(lo, hi):
    assert lo >= 4
    return 1 << (lo - 1).bit_length() <= hi


def scratch():
    # Project onto the tested positions plus the units digit.
    # Use a reduced radix to enumerate every projected residue.
    r, b = 2, 5
    n = 1 << r
    d = b ** (n + 1)
    branches = {}
    for i in range(r):
        for bit in (0, 1):
            branches[i, bit] = {
                sum(c * b**j for j, c in enumerate(digits))
                for digits in product(range(b), repeat=n + 1)
                if all(digits[j + 1] == 0 for j in range(n) if ((j >> i) & 1) == bit)
            }
        assert set(range(d)) <= {x + y for x in branches[i, 0] for y in branches[i, 1]}
    mixed = {
        (x + y) % d
        for x in branches[0, 0] | branches[0, 1]
        for y in branches[1, 0] | branches[1, 1]
    }
    assert all(any((x // (b**j)) % b < r for j in range(1, n + 1)) for x in mixed)
    assert not any((-i) % d in mixed for i in range(1, b))
    print("Projected radix-5 mixed residues", len(mixed), "out of", d)


def check_words():
    count = 0
    for r in range(2, 13):
        n = 1 << r
        masks = [
            [sum(1 << w for w in range(n) if ((w >> i) & 1) == b) for b in (0, 1)]
            for i in range(r)
        ]
        for word in product((0, 1), repeat=r):
            forced = (1 << n) - 1
            for i, b in enumerate(word):
                forced &= masks[i][b]
            assert forced.bit_count() == 1
            count += 1
    print("Branch words checked for unique common zero position", count)


def check_levels():
    count = 0
    for r in (2, 4, 8, 16, 32, 64, 128, 256):
        a = 8 * r
        b = 2 ** (2 * r + 4)
        assert 2 * a < b and 2 * r + 1 < b
        assert not has_power(r * (a - 2) + 2 * r + 1, r * (2 * a - 5) + 2 * r + 1)
        for k in range(r + 1):
            for h in range(2 * k // 53 + 4):
                if k + h == 0:
                    continue
                for u in range(k + h + 2):
                    assert has_power(
                        k * (a - 2) + 5 * h + u, k * (2 * a - 5) + 64 * h + u
                    )
                    count += 1
    print("Small-shift low-interval tests", count)


def check_repeats():
    count = 0
    for r in (2, 4, 8):
        n = 2**r
        b = 2 ** (2 * r + 4)
        d = b ** (n + 1)
        m = b ** (n * n + n + 1)
        assert m - 3 - 6 * d > 2 * r + 1
        assert m + 6 * d - 1 >= 60 * d
        assert 10 * (m + 6 * d - 1) <= 11 * (m - 6 * d - 3)
        for t in range(1, 10):
            for j in range(r + 1):
                for h in range(6):
                    for u in range(2 * t + j + h + 2):
                        lo = 6 * d * t + j * (8 * r - 2) + 5 * h + u
                        hi = (6 * d + m - 1) * t + j * (16 * r - 5) + 64 * h + u
                        assert hi >= 2 * lo and has_power(lo, hi)
                        count += 1
    print("Equal-pair high-interval tests", count)


def check_two_choices():
    # Exhaust the endpoint cases of the nested library estimate. These
    # inequalities are the ones needed when a particular level has
    # overwhelmingly larger unit price than every earlier level.
    count = 0
    for r in (16, 32, 64, 128):
        a = 8 * r
        for k in range(1, r + 1):
            for m in range((2 * (k + r // 100) + 1) // 10 + r // 100 + 2):
                for u in range(k + m + 2):
                    # If k is a power and the low option fails to hit ka,
                    # use the smallest possible lower price in that case.
                    if k & (k - 1) == 0:
                        w_min = max(5 * m, 2 * k + 1 - u)
                        assert 10 * w_min + u >= 5 * k
                    else:
                        p = a * (1 << k.bit_length())
                        assert k * (a - 2) + a - 1 <= p <= k * (2 * a - 5)
                    count += 1
    print("Separated-level choice inequalities", count)


if __name__ == "__main__":
    scratch()
    check_words()
    check_levels()
    check_repeats()
    check_two_choices()
