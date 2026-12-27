"""Finite controls for rail_tail and parallel_trees. Python 3.10+.
The rung words test arithmetic. They do not assert full-degree realizability.
"""
from itertools import combinations_with_replacement, product


def power(x):
    return x >= 2 and x & (x - 1) == 0


def threshold(E):
    b = max(E)
    bad = [t for t in range(1, b + 1)
           if 2 * sum(y > b - t for y in E) <= t]
    return max(bad, default=0) + 1


def pairs():
    cap = 8
    rows = []
    for m in range(1, 1 << cap):
        E = {1 + i for i in range(cap) if m >> i & 1}
        rows.append((E, threshold(E), max(E)))
    total = forced = surviving = narrow = 0
    for (E, e, r), (F, f, s) in combinations_with_replacement(rows, 2):
        K = max(e, f)
        sums = {x + y for x in E for y in F}
        for delta in range(1, 14):
            total += 1
            exact = any(power(delta + value) for value in sums)
            for D in (2, 4, 8, 16):
                t = r + s + delta - D + 1
                if K <= t <= min(r, s):
                    assert D - delta in sums
                    forced += 1
            if exact:
                continue
            surviving += 1
            R = 1 << (r.bit_length() - 1)
            if R <= s < 2 * R and K <= delta < R:
                assert min(2 * R - s, 2 * R - r) <= delta
                assert delta < 4 * R - r - s + K
                narrow += 1
    print("nonempty half-price sets through 8", len(rows),
          "pair-distance tests", total, "forced witnesses", forced,
          "avoiding", surviving, "same-scale spacing tests", narrow)


def ladder():
    # Physical prices, before division by two.
    alphabet = [(1,)] + [(2 * p, 2 * (q + 1))
                         for p, q in product((2, 4, 8), repeat=2)]
    upto = 8
    counts = [0] * (upto + 1)
    tests = [0, 0, 0]

    def check(word):
        h = len(word)
        counts[h] += 1
        if word[-1] == (1,):
            return
        # Every crossing uses one rung and two rail prefixes.
        E = {(p + 2 * i) // 2 for i, row in enumerate(word)
             for p in row if p % 2 == 0}
        b = max(E)
        outputs = [(i, i + row[0] // 2, i + row[1] // 2)
                   for i, row in enumerate(word) if len(row) > 1]
        seen = set()
        for i, first, second in outputs:
            assert first not in seen and second not in seen
            assert first in E and second in E and (first ^ second) & 1
            seen.add(first)
            tests[0] += 1

        last = max(word[-1]) // 2
        if b != h - 1 + last:
            return
        # Here the last option really is a longest-even descent.
        for t in range(last + 1, b + 1):
            tests[1] += 1
            if 2 * sum(x > b - t for x in E) > t:
                continue
            tests[2] += 1
            r = t - last
            runs = []
            for i in range(h - 1 - r, h - 1):
                if not runs or (len(word[i]) > 1 and len(word[i-1]) > 1):
                    runs.append([])
                runs[-1].append(i)
            assert len(runs) <= last + 2
            w = 0
            for run in reversed(runs):
                L = len(run)
                extras = [y for i, x, y in outputs if i in run]
                assert len(set(extras)) <= w + last + 2
                assert L // 2 <= ((w + last + 2) *
                                  (L + w + last).bit_length())
                w += L

    def grow(word):
        n = len(word)
        if n:
            check(word)
        if n < upto:
            for row in alphabet:
                if any(power(a + b + 2 * (n - j))
                       for j, old in enumerate(word) for a in old for b in row):
                    continue
                grow(word + [row])

    grow([])
    print("admissible synthetic rung words by length", counts[1:])
    print("primary and secondary checks", tests[0], "suffix tests", tests[1],
          "short deficient tails with run bound checked", tests[2])


if __name__ == "__main__":
    pairs()
    ladder()
