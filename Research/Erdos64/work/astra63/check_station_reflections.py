"""Elementary checks for station_reflections.md, no asymptotic claim."""
from itertools import combinations
from random import Random


def two_part_and_size(g):
    q = g & -g
    u = g // q
    return q, u, (2 * u - 1).bit_length()


def reflect_complement(g, d, s):
    return set(range(g)) - {(d - x) % g for x in s}


def allowable(g, s):
    q, u, k = two_part_and_size(g)
    if (g - 2 * len(s)) * 50 * k <= u:
        return True
    a = [sum(x % q == j for x in s) for j in range(q)]
    return ((g - 2 * len(s)) * 5000 * k <= g and
            100 * sum(min(a[j], a[-j]) for j in range(q)) >= g)


def small_exact():
    # Given S_* and an eligible size, propagate all possible sets S_j
    # avoiding the two required sums. For this range the size must be g/2,
    # so reflections are forced, and odd g needs no separate search.
    tests = 0
    for g in range(2, 17, 2):
        q, u, k = two_part_and_size(g)
        for b in range(1, 4):
            r = q << b
            for choice in combinations(range(g), g // 2):
                base = set(choice)
                assert allowable(g, base)
                prev = reflect_complement(g, r, base)
                for j in range(1, k + 2):
                    cur = reflect_complement(g, r << j, base)
                    if cur != reflect_complement(g, r << (j - 1), prev):
                        break
                    prev = cur
                else:
                    raise AssertionError((g, r, base))
                tests += 1
    return tests


def translations():
    rng = Random(121040)
    tests = 0
    for g in range(1, 701):
        q, u, k = two_part_and_size(g)
        r = q << rng.randrange(20)
        s = {x for x in range(g) if rng.randrange(2)}
        t = {x for x in range(g) if rng.randrange(2)}
        D = r << rng.randrange(k + 1)
        s1 = reflect_complement(g, D, s)
        t1 = reflect_complement(g, D, t)
        assert len(s ^ t) == len(s1 ^ t1)
        assert reflect_complement(g, D, s1) == s
        s2 = reflect_complement(g, 2 * D, s1)
        assert s2 == {(x + D) % g for x in s}
        sums = {0}
        for j in range(1, k + 1):
            sums |= {(x + (r << j)) % g for x in sums}
        assert sums == set(range(0, g, q))
        a = [sum(x % q == j for x in s) for j in range(q)]
        err = sum(abs(a[j] + a[-j] - u) for j in range(q))
        assert err <= len(s ^ s1)
        assert sum(min(x, u - x) for x in a) >= (
            sum(min(a[j], a[-j]) for j in range(q)) - err)
        cost = sum(len(s ^ {(x + d) % g for x in s}) for d in sums)
        assert cost == 2 * sum(x * (u - x) for x in a)
        tests += 1
    return tests


def marker_rounding():
    rng = Random(331002)
    tests = 0
    for logB in (8, 15, 20, 40, 160):
        B = 1 << logB
        # Use large parent lengths so all dyadic divisibilities are exact.
        L = B**10
        T = B**40
        for k in range(1, logB - 3):
            R = T >> (k + 4)
            e = T // L
            for sigma in (-1, 1):
                b = rng.randrange(L // 4)
                idx = [b]
                for j in range(k + 2):
                    D = R << j
                    assert (D - sigma * (D // B**6)) % e == 0
                    idx.append(b + (D - sigma * (D // B**6)) // e)
                assert idx[-1] < L
                assert idx == sorted(set(idx))
                x = [z * e + rng.randrange(e) for z in idx]
                for i in range(1, len(x)):
                    for j in ({0, i - 1} if i > 1 else {0}):
                        D = R << (i - 1 if j == 0 else i - 2)
                        cost = rng.randrange(-8 * B, 8 * B + 1)
                        corr = sigma * (D - x[i] + x[j] - cost)
                        assert D < 2 * B**6 * corr < 4 * D
                        assert corr <= D // (128 * B**3)
                        assert corr > B**4
                        tests += 1
    return tests


if __name__ == "__main__":
    print("Forced-reflection tests:", small_exact())
    print("Translation and class-count identities:", translations())
    print("Marker chains, signs and rank rounding:", marker_rounding())
