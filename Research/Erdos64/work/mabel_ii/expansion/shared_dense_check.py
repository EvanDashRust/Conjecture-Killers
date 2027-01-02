"""Finite checks for shared_ladder_offers.md and shared_leviathan_dense.md.

Run python -B shared_dense_check.py. Only the standard library is needed.
"""
from collections import Counter
from itertools import combinations, product
from math import gcd
from random import Random


def dyadic(n):
    return n >= 4 and not n & (n - 1)


def reachable_sets():
    count = tested = 0
    for B in range(1, 9):
        for mask in range(1 << (B - 1)):
            A = [0, B] + [i for i in range(1, B) if mask & (1 << (i-1))]
            g = gcd(*A)
            C = 2 * B * B
            bitset = 1
            for t in range(6 * B + 1):
                count += 1
                for residual in range(C, t * B - C + 1, g):
                    assert all(a % g == 0 for a in A)
                    assert bitset & (1 << residual)
                    tested += 1
                state = bitset
                for a in A[1:]:
                    bitset |= state << a
    phases = 0
    for g in range(1, 2000):
        for c in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024):
            if 2*c % (g & -g):
                continue
            odd = g // (g & -g)
            p = 1
            while pow(2, p, odd) != 1 % odd:
                p += 1
                assert p <= odd
            assert (2 * c * (2 ** p - 1)) % g == 0
            phases += 1
    print("Coin trials", count, "covered residuals", tested, "compatible phases", phases)


def crossings():
    """Use a prescribed local target in its phase, to test the crossing step."""
    rng = Random(104729)
    n = 0
    for g, w, A, D in [(1, 3, (0, 1, 3), 8192), (2, 1, (0, 2, 6), 16384),
                       (3, 1, (0, 3), 32768), (4, 2, (0, 4, 8), 16384),
                       (6, 1, (0, 6), 32768), (8, 4, (0, 8), 65536)]:
        mu = 2 * w + max(A)
        assert D % g == mu % g
        for drift in (-1, 0, 1):
            for trial in range(8):
                x = y = 0
                signs = set()
                for j in range(1, 2 * D):
                    step = rng.choice([1, 1, 2])
                    x += g * step
                    direction = rng.choice([-1, 0, 1, drift, drift])
                    signs.add(direction)
                    y += g * rng.randint(1, step) * direction
                    if 2 * (x + mu + abs(y)) + j < 2 * D:
                        continue
                    r = D - x - mu - abs(y)
                    C = 2 * max(A)**2
                    assert {-1, 1} <= signs and C <= r <= (j-1)*max(A)-C
                    assert r % g == 0 and r // g <= j-1 and g in A
                    n += 1
                    break
                else:
                    raise AssertionError("missed target")
    print("Signed-coordinate first crossings", n)


def walk(n, a, b):
    return [(n, i) for i in range(a, b + 1)]


def physical_packets():
    # A bank of variable packets with two fixed end stations and true Q sites.
    # Real top rail has short length b and long reference length l at each.
    hits = lifts = repeated = 0
    for y in ((0, 2, 4, 6, 8, 10, 12, 14), (0, 0, 1, -1, -1, 0, 0, 1),
              (0, 0, 0, 0, 0, 0, 0, 0), (4, 3, 2, 1, 0, -1, 0, 1)):
        for g, p in ((1, 1), (2, 1), (3, 1), (4, 2)):
            b, l = 2, 2+g
            ref = [[("a", i)] + walk(("r", i), 1, l-1) + [("b", i)]
                   for i in range(len(y))]
            other = [[("a", i), ("m", i), ("b", i)] for i in range(len(y))]
            for u in range(1, l):
                arms = [[ref[i][u]] + walk(("s", i), 1, p-1) + [("q", y[i])]
                        for i in range(len(y))]
                for i, j in combinations(range(len(y)), 2):
                    for menu in product((0, 1), repeat=j-i-1):
                        path = arms[i][::-1] + ref[i][u+1:]
                        for h, pick in enumerate(menu, i+1):
                            path += ref[h] if pick else other[h]
                        path += ref[j][:u] + arms[j]
                        if y[i] != y[j]:
                            step = 1 if y[i] > y[j] else -1
                            path += [("q", z) for z in range(y[j]+step, y[i]+step, step)]
                        power = (j-i)*(b+1) + 2*p + l-b + abs(y[j]-y[i]) + g*sum(menu)
                        assert path[0] == path[-1]
                        assert len(set(path[:-1])) == power == len(path)-1
                        lifts += 1
                        hits += dyadic(power)
                        repeated += y[i] == y[j]
    print("Packet lifts", lifts, "repeated endpoints", repeated, "power hits", hits)


def images():
    rng = Random(441)
    tests = paired = pruned = kept = 0
    M = 384
    J, D = 16, 64
    for _ in range(600):
        sites = sorted(rng.sample(range(M), 350))
        prices = {i: 1 << rng.randrange(5) for i in sites}
        rng.shuffle(sites)
        conflict = {}
        by_image = {}
        for a, b in zip(sites[::2], sites[1::2]):
            conflict[a] = b
            conflict[b] = a
            aa = {a+prices[a], a-prices[a]+D}
            bb = {b+prices[b], b-prices[b]+D}
            assert len(aa) == len(bb) == 2
            assert len(aa & bb) <= 1
            pruned += len(aa & bb)
            for i, bucket in ((a, aa), (b, bb-aa)):
                for val in bucket:
                    assert 1 <= val <= M + D
                    by_image.setdefault(val, []).append(i)
        cells = []
        for group in by_image.values():
            for a, b in zip(group[::2], group[1::2]):
                assert a != b and conflict[a] != b
                power = abs(a-b) + prices[a] + prices[b]
                assert dyadic(power) and power <= D
                cells.append((min(a, b), max(a, b), power))
        paired += len(cells)
        assert len(cells)*2 >= 350 * 1.5 - M - D
        seen = Counter(v for a, b, power in cells for v in (a, b))
        assert max(seen.values()) <= 2
        common = Counter(k for a, b, k in cells).most_common(1)[0][0]
        old = [(a, b) for a, b, k in cells if k == common]
        selected = []
        for a, b in old:
            if not any((a <= d and b >= c) or conflict[a] in (c,d)
                       or conflict[b] in (c,d) for c, d in selected):
                selected.append((a, b))
        assert len(selected)*(6*D+12) >= len(old)
        for (a,b), (c,d) in combinations(selected, 2):
            assert a > d or c > b
            assert conflict[a] not in (c,d) and conflict[b] not in (c,d)
        kept += len(selected)
        tests += 1
    print("Matching image rails", tests, "entries removed", pruned,
          "pairs", paired, "greedy lifts", kept)


def strips():
    rng = Random(123)
    tests = checks = 0
    for _ in range(300):
        blocks = [rng.choice((1, 1, 2, 3, 5, 13, 144)) for _ in range(80)]
        m = sum(blocks)
        marks = {sum(blocks[:i]) for i in rng.sample(range(len(blocks)), 20)}
        h, H, r, L = 3, 16, 32, 8
        near = [sum(abs(j - i) <= h for j in marks) for i in range(m)]
        good = [near[i] > 0 and sum(abs(j-i) <= H for j in marks) >= 2
                for i in range(m)]
        strips = [min(abs(j-i) for j in marks) <= r for i in range(m)]
        runs = sum(x and (not i or not strips[i-1]) for i, x in enumerate(strips))
        assert runs <= m/r + 1
        assert sum(x>0 for x in near)-sum(good) <= (2*h+1)*(m/(H-h)+1)
        for j in range(0, len(blocks), L):
            i, k = sum(blocks[:j]), sum(blocks[:j+L])
            assert sum(good[i:k]) <= L*(2*h+1)+2*h+2
            checks += 1
        tests += 1
    print("Strip tests", tests, "whole cells", checks)


if __name__ == "__main__":
    reachable_sets()
    crossings()
    physical_packets()
    images()
    strips()
