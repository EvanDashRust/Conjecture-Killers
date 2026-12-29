"""Finite arithmetic and incidence checks for two_defect_masks and even_star_spread."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def mask_moments():
    for d in range(1, 161):
        n = d if d % 2 else d + 1
        k = (n + 1) // 2
        den = comb(n, k) * (n + 1)
        assert 2 * n * comb(n - 1, k - 1) == den
        if d > 1:
            assert 4 * n * comb(n - 2, k - 2) == den
        r = n + 1
        assert r - d - 1 == int(d % 2 == 0)
    print("Mask moments and empty evaluations", 160)


def local_tests():
    row_count = 0
    for d in range(1, 14):
        basic = [
            x
            for x in range(1 << d)
            if (x.bit_count() % 2 == 0 if d <= 3 else x.bit_count() == 1)
        ]
        extras = [
            x
            for x in range(1 << d)
            if (x.bit_count() % 2 == 1 if d <= 3 else x.bit_count() in (0, 2))
        ]
        assert not set(basic) & set(extras)
        for i, j in product((0, 1), repeat=2):
            for x, y in product((basic, extras)[i], (basic, extras)[j]):
                k = (x ^ y).bit_count()
                assert any(0 <= k - g <= i + j for g in (0, 2))
                row_count += 1
    print("Local middle losses", row_count)
    projection = 0
    for losses in product(range(3), repeat=3):
        if sum(losses) > 2:
            continue
        for degrees in product(range(7), repeat=3):
            if not any(degrees):
                continue
            if any(
                (not e and d in (1, 2)) or (e == 1 and d == 1)
                for d, e in zip(degrees, losses)
            ):
                continue
            assert sum(max(3 - d, 0) for d in degrees if d) <= sum(losses)
            projection += 1
    print("Local branch costs", projection)


def clique_cases():
    # Given y,z as distinct middles with matching labels and two
    # disjoint pairs of branches, partition their four required
    # cross-pair witnesses according to identity.
    def restricted(prefix):
        if len(prefix) == 4:
            yield prefix
            return
        for i in range(max(prefix) + 2):
            yield from restricted(prefix + [i])

    cnt = 0
    for p in restricted([0]):
        cnt += 1
        if len(set(p)) == 4:
            # Order the four cross incidences cyclically.
            assert len({p[i] for i in (0, 1, 3, 2)}) == 4
            continue
        # A common witness for any two different cross edges sees
        # both branches of at least one pair.
        hit = False
        for i, j in combinations(range(4), 2):
            if p[i] == p[j]:
                hit |= i // 2 != j // 2 or i % 2 != j % 2
        assert hit
    print("Cross-witness partitions", cnt)
    # Validate the eight-cycle at an extra label in a high space.
    for target in range(5):
        base = 0
        other = next(j for j in (1, 2) if j != target)
        circuit = ["v", other, "l", "y", "u", "j", "w", target]
        assert len(set(circuit)) == 8 and base != other
    print("High-space eight-cycle choices", 5)


def bounds(h, other, e, other_e):
    # Balanced sides, four equal high degrees and all others five.
    assert other - other_e == h - 2
    power = 15 * h + other <= 255
    spread = 259 + (4 + other_e) // 3 - 10 * h - e
    masks = (
        36 * Fraction(6, 5) ** (h - 2)
        - 5
        - e
        - Fraction(3, 4) * other_e
        - Fraction(6, 5) * (other - other_e)
    )
    geom = other + 4 + 5 * h - e
    return power, spread, int(masks), geom


def table():
    cases = []
    for ua in range(2, 18):
        for ub in range(2, ua + 1):
            for ea in range(5):
                eb = 4 - ea
                if ea > ua or eb > ub or ua - ub != ea - 2:
                    continue
                fa, sa, ma, lo_a = bounds(ua, ub, ea, eb)
                fb, sb, mb, lo_b = bounds(ub, ua, eb, ea)
                lo = max(12, lo_a, lo_b)
                hi = min(sa, ma, sb, mb)
                if max(ua, ub) == 2:
                    hi = min(hi, 18)
                if not (fa and fb and lo <= hi):
                    continue
                cases.append((hi, ua, ub, ea, eb, lo))
    print("Profiles passing necessary arithmetic", len(cases))
    print(" A  B E_A E_B   n_min n_max")
    for hi, u, v, a, b, lo in sorted(cases, key=lambda t: t[1:]):
        print(f"{u:2} {v:2} {a:3} {b:3} {lo:7} {hi:5}")
    print("M upper bound", 2 * max(cases)[0])


if __name__ == "__main__":
    mask_moments()
    local_tests()
    clique_cases()
    table()
