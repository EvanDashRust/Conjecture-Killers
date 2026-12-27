"""Small finite check of stub closure parity and the metric margins in rotation.md."""

from itertools import product, permutations


def counts(n):
    # Interval i has original ports i and i+1.  Encode a closure by the
    # orientation and order of its n-1 intervals, and intermediate centers.
    original = tuple(v for i in range(n - 1) for v in (i, i + 1))
    demands = []
    for inside in permutations(range(1, n - 1)):
        ctrs = (0, *inside, n - 1)
        for order in permutations(range(n - 1)):
            for dirs in product((0, 1), repeat=n - 1):
                required = [None] * len(original)
                for t, (i, d) in enumerate(zip(order, dirs)):
                    required[2 * i + d] = ctrs[t]
                    required[2 * i + 1 - d] = ctrs[t + 1]
                demands.append([(k, y) for k, (x, y) in enumerate(zip(original, required))
                                if x != y])
    assert demands.count([]) == 1
    trials, low, high = 0, 1 << 60, 0
    for alternative in product(*[[y for y in range(n) if y != x] for x in original]):
        c = sum(all(alternative[k] == y for k, y in d) for d in demands)
        assert c >= 2 and c % 2 == 0
        trials += 1
        low, high = min(low, c), max(high, c)
    return trials, low, high


def margins():
    for j in range(10, 35):
        d = 1 << j
        l, w, y = 5 * d // 4, d // 8, d // 8
        assert all(a % 16 == 0 for a in (l, w, y))
        assert l - y > d
        assert l + y + w + l // 16 + 2 < 2 * d
        assert w - 1 > d // 16
    # A multiple of 16 plus an odd number is odd.  A nonzero
    # rung-pair separation multiple of 16 contributes 2 mod 4.
    return 25


if __name__ == "__main__":
    for size in range(2, 5):
        print("centers", size, "systems, min and max closures", counts(size))
    print("obstruction scales with correct margins", margins())
