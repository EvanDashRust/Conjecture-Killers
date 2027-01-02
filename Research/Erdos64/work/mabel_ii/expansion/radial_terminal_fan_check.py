"""Finite controls for radial_terminal_fan.md. Run with python -B."""
from itertools import combinations, product
from math import gcd, log, ceil
from random import Random

rng = Random(202701021018)
counts = {"positions": 0, "orientations": 0, "tripods": 0, "batches": 0,
          "passages": 0, "density": 0}


def sums(a, b, s):
    return {(x + y) % s for x in a for y in b}


def diffs(a, s):
    return sums(a, {-x % s for x in a}, s)


def grow(s, kappa_den):
    # A new history-dependent family each time, including two consecutive offers.
    b = rng.randrange(s)
    active = {0, b, (b + 1) % s}
    m = 2 * kappa_den
    steps = 1
    while len(active) < s / m:
        permitted = set()
        while len(diffs(permitted, s)) * kappa_den < s:
            a = rng.randrange(s)
            permitted.update((a, (a + 1) % s))
        expanded = max((sums(active, {0, x}, s) for x in permitted), key=len)
        assert 4 * len(expanded) >= 5 * len(active)
        active = expanded
        steps += 1
    assert gcd(s, *active) == 1
    assert steps <= 1 + ceil(log(s, 1.25))
    return active


def physical(t, qi, qj):
    # The two routes share only exterior q. The terminal walk is tested directly.
    u, v, a, b = (("anchor", x) for x in "uvab")
    p = [u] + [("c", x) for x in range(1, t)] + [v]
    q = [a] + [("d", x) for x in range(1, t)] + [b]
    i, j = rng.randrange(1, t), rng.randrange(1, t)
    for f, g in product((1, -1), repeat=2):
        path = (p[:i + 1] if f == 1 else p[t:i - 1:-1])
        path += [("left", x) for x in range(1, qi)] + [("label", 0)]
        path += [("right", x) for x in range(1, qj)]
        path += q[j:] if g == -1 else q[j::-1]
        assert len(path) == len(set(path))
        assert (len(path) - 1 - qi - qj - f * i - g * j) % t == 0
        counts["passages"] += 1


def main():
    for s in range(3, 84):
        if s & (s - 1) == 0:
            continue
        gap = s // gcd(2, s)
        for multiple in range(1, 6):
            length = gap * multiple
            lo = sorted(i for i in range(s) if 2 * i % s == 0)
            multiplicities = {}
            for i in range(1, length + 1):
                multiplicities[2 * i % s] = multiplicities.get(2 * i % s, 0) + 1
                for u in lo:
                    v = (length - u) % s
                    assert v in lo
                    assert (length - i + v + i + u) % s == 0
                    assert ((2 * i - length - u + v) % s == 0) == (i % gap == 0)
                    counts["positions"] += 1
                if i % gap == 0:
                    continue
                u = rng.choice(lo)
                prices = [rng.randrange(s) for _ in range(2)]
                z, w = (u + i) % s, rng.randrange(s)
                for drop in product((-1, 1), repeat=2):
                    available = {(x * z + y * w + sum(prices)) % s
                                 for x, y in product((-1, 1), repeat=2)
                                 if (x, y) != drop}
                    assert 2 * i % s in diffs(available, s)
                    counts["orientations"] += 1
            assert set(multiplicities.values()) == {multiple}

        for index in range(18):
            physical(gap * 3, rng.randrange(2, 13), rng.randrange(2, 13))
            choices = {}
            for i in range(1, gap):
                if rng.randrange(2):
                    choices[i] = {rng.randrange(s) for _ in range(rng.randrange(1, s))}
            plus = {(x + i) % s for i, a in choices.items() for x in a}
            minus = {(x - i) % s for i, a in choices.items() for x in a}
            assert sum(map(len, choices.values())) <= len(plus) * len(minus)
            for a in (plus, minus):
                b = {rng.randrange(s) for _ in range(rng.randrange(1, s))}
                target = 2 ** rng.randrange(2, 40) % s
                if target not in sums(a, b, s):
                    assert len(a) + len(b) <= s
            counts["density"] += 1

        if s <= 40:
            between = range(1, s // 5 + 1)
            for x, y, z in product(between, repeat=3):
                # Test every possible residue spacing compatible with the first two
                # lengths, then check failure of the third independently.
                a = (x + y) % s
                b = (y + z) % s
                assert (a + b - x - z) % s != 0
                counts["tripods"] += 1

        for den in (2, 4, 9, 13):
            result = {0}
            for _ in range(4 * den + 2):
                batch = grow(s, den)
                ext = sums(result, batch, s)
                if len(ext) < s:
                    assert 2 * len(ext) >= 2 * len(result) + len(batch)
                result = ext
                counts["batches"] += 1
            assert len(result) == s

    print("PASS  genuine routes, old positions, orientation losses, tripod obstruction")
    print("PASS  adaptive batches and signed-residue restrictions")
    print("  ".join(f"{key}={value}" for key, value in counts.items()))


if __name__ == "__main__":
    main()
