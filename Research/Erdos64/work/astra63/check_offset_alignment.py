"""Finite arithmetic controls only. These do not construct bodies or test graph comparisons."""

import random


def bits_test():
    positions = (2, 6, 10)
    ceiling = 14
    limit = 1 << ceiling
    mask = sum(1 << p for p in positions)
    checks = 0
    for word in range(limit):
        if any(((word >> (p + 1)) & 7) in (0, 7) for p in positions):
            continue
        for p in positions:
            q = 1 << p
            assert 0 <= word - q < word + q < limit
            for sign in (-1, 1):
                assert ((word ^ (word + sign * q)) & mask) == q
            lower = word - q
            for exponent in range(ceiling + 1):
                toggled = (lower ^ (lower + (1 << exponent))) & mask
                assert toggled.bit_count() <= 1
                checks += 1
            if word >> p & 3 == 1:
                for weights in range(8):
                    def marker(y):
                        return sum(
                            ((y >> r & 1) * (weights >> k & 1)) + (y >> (r + 1) & 1)
                            for k, r in enumerate(positions)
                        ) % 2
                    if marker(word) == (weights >> positions.index(p)) & 1:
                        assert (marker(word - q), marker(word + q)) == (0, 1)
    return checks


def label_test():
    # In one edge coordinate the two incident labels prescribe zero and e.
    e, group = 1, range(8)
    tested = 0
    for value in group:
        if value not in (0, e):
            for prescription in (0, e):
                vector = value ^ prescription
                assert vector != e and value ^ vector == prescription
                tested += 1
    for vector in group:
        if vector != e:
            assert 0 ^ vector != e
    for power in (16, 32, 64):
        for shift in range(1, power // 2):
            for residue in range(power):
                neighbors = {y for y in range(power)
                             if (2 * (y - residue) - shift) % (2 * power) == 0
                             or (2 * (y - residue) + shift) % (2 * power) == 0}
                for u in neighbors:
                    for v in neighbors:
                        assert (2 * (u - v) - shift) % (2 * power) != 0
                        assert (2 * (u - v) + shift) % (2 * power) != 0
                        tested += 1
    return tested


def word_test():
    word = [int(x) for x in "0000010011111011"]
    assert all(word[k] != word[k + 8] for k in range(8))
    assert [sum(word[k] != word[(a - k) % 16] for k in range(16))
            for a in range(16)] == [10, 8, 10, 4, 2, 8, 6, 4, 6, 8, 6, 12, 14, 8, 10, 12]
    counts = []
    for length in (16, 32, 64, 128):
        row_count = 0
        for p in range(length):
            for q in range(length):
                coords = [p, -p, q, -q, -p - q, p + q]
                if len({x % (length // 2) for x in coords}) == 6:
                    row_count += 1
        assert row_count >= length * (length - 60)
        counts.append(row_count)

    # A random finite control of the six-letter placement lemma.
    rng = random.Random(6020)
    length = 256
    word = [rng.randrange(2) for _ in range(length // 2)]
    word += [1 - x for x in word]
    for _ in range(10000):
        a, b, c, d, e, f = (rng.randrange(length) for _ in range(6))
        target = tuple(rng.randrange(2) for _ in range(6))
        assert any(
            (word[(a + p) % length], word[(b - p) % length],
             word[(c + q) % length], word[(d - q) % length],
             word[(e - p - q) % length], word[(f + p + q) % length]) == target
            for p in range(length) for q in range(length)
        )
    return counts


def core_count():
    # A numerical J where both probabilistic estimates are small.
    # Reflection bound uses centered independent +/-2 variables from the orbits.
    size = 1 << 42
    eps = 1 / 32
    request_log2_bound = 6 + 6 * 42 - size / 6400
    reflection_bound = size * (3 * 16 * (size / 4) ** 2) / (eps * size - 2) ** 4
    assert request_log2_bound < -1 and reflection_bound < 0.5
    return request_log2_bound, reflection_bound


if __name__ == "__main__":
    print("weighted carry trials", bits_test())
    print("tag tests", label_test())
    print("independent-index candidates", word_test())
    print("sampled six-bit requests passed", 10000)
    print("example word failure bounds (first log2)", core_count())
    print("finite controls only; no graph or full asymptotic certification")
