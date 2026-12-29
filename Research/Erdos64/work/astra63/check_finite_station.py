"""Arithmetic coverage checks for finite_station.md and cyclic_station.md."""

from itertools import product, combinations
from random import Random

RNG = Random(642716)


def allowed(a, b, segments, t):
    low = a + b + sum(segments)
    prev = 1 << ((low - 1).bit_length() - 1)
    return 2 * (low - prev) < 2 * t + sum(min(t, s) for s in segments)


def cycle_check():
    numbers = []
    for n, cap, t in [(3, 6, 2), (4, 4, 1), (5, 3, 1)]:
        tests = good = 0
        for prices in product(range(1, cap + 1), repeat=2 * n):
            tests += 1
            a, b = prices[:n], prices[n:]
            passes = True
            for i, j in combinations(range(n), 2):
                for path in (b[i:j], b[j:] + b[:i]):
                    l = a[i] + a[j] + sum(path)
                    u = 2 * l - 2 * t - sum(min(t, x) for x in path)
                    by_hit = not any(l <= 1 << k <= u for k in range(2, u.bit_length() + 1))
                    # The pair interval must be nonempty for the direct witness test.
                    if u >= l:
                        assert allowed(a[i], a[j], path, t) == by_hit
                    if not allowed(a[i], a[j], path, t):
                        passes = False
                        break
                if not passes:
                    break
            good += passes
        numbers.append((n, tests, good))
    return numbers


def annuli():
    for _ in range(5000):
        t = RNG.randint(1, 50)
        spots = sorted(RNG.sample(range(10000), 8))
        # Greedily thin to satisfy the common-power four-position restriction.
        keep = []
        for v in spots:
            if all(
                2 * (c - b) < 4 * t + (b - a) + (v - c)
                for a, b, c in combinations(keep, 3)
            ):
                keep.append(v)
        u, i = min((q - p, j) for j, (p, q) in enumerate(zip(keep, keep[1:])))
        for coordinates in (
            [keep[i] - x for x in keep[:i]],
            [x - keep[i + 1] for x in keep[i + 2:]],
        ):
            r = 8 * t + 2 * u
            while r <= 10000:
                assert sum(r <= d < 2 * r for d in coordinates) <= 1
                r *= 2


def constants():
    for t in [1, 2, 3, 5, 10, 128, 1000000]:
        for ell in range(1, 257):
            k = 40 * (t + ell) * ell**2
            assert (16 * t + 8 + 2 * ell) * ell**2 < k - 1
            assert 2**14 * 12 * t * k + 7 * t * k < 2**19 * t * k
        for i in range(1, 71):
            c = 2**600 * t
            r = c // (4**i * 4)
            j = 2 ** (69 + 2 * i)
            assert r >= 2**22 * j**2 * t
            assert j * r >= 2**67 * c
        for j in [1, 2, 400, 1001] + [2 ** (69 + 2 * i) for i in range(1, 71)]:
            r, m = 2**22 * j**2 * t, 1000 * j + 1
            assert r // (4 * m) - 2 * t > 20 * j * t
            assert r // (8 * m) - 2 * t >= r // (16 * m)
    assert 2**64 // 200 > 2**22 * 400**2


def shell_identity():
    checked = 0
    for _ in range(5000):
        x = RNG.randint(10, 1000)
        a = [0]
        for _ in range(4):
            a.append(a[-1] + RNG.randint(101 * x, 3000 * x))
        # The same reverse-power color cannot fit all oriented forward tests.
        base = RNG.randrange(-100 * x, 10**9 * x)
        vals = {}
        for i, j in combinations(range(5), 2):
            vals[i, j] = base + 2 * (a[j] - a[i]) + RNG.randint(-2 * x, 2 * x)
        assert vals[0, 4] > max(vals[0, 3], vals[1, 4])
        assert vals[1, 3] - vals[1, 2] > 100 * x
        assert abs(vals[0, 3] + vals[1, 4] - vals[0, 4] - vals[1, 3]) <= 8 * x
        checked += 1
    return checked


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("ordered cycle tests (n, cases, survivors)", cycle_check())
    print("same-color shell tests", shell_identity())
    annuli()
    print("common-power annulus tests 5000")
    constants()
    print("end margins and geometric window constants OK")
