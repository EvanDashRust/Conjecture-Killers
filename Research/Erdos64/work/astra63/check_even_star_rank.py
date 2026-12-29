"""Finite controls for even_star_rank.md. Synthetic incidence systems only."""

from collections import Counter
from itertools import combinations, product
from random import Random


def rank(rows):
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length()
            if j in pivots:
                row ^= pivots[j]
            else:
                pivots[j] = row
                break
    return len(pivots)


def physical_filter(a, groups):
    # All states using zero or two at each middle. States with at most
    # one active branch below three are forbidden in a licensed system.
    counts = [0] * a
    pairs = [list(combinations(g, 2)) for g in groups]

    def check(i, active):
        if i == len(groups):
            return not active or sum(d in (1, 2) for d in counts) > 1
        for u, v in pairs[i]:
            counts[u] += 1
            counts[v] += 1
            ok = check(i + 1, True)
            counts[u] -= 1
            counts[v] -= 1
            if not ok:
                return False
        return check(i + 1, active)

    return check(0, False)


def evaluate(a, groups, stats):
    degrees = [sum(i in g for g in groups) for i in range(a)]
    if min(degrees) < 2:
        return
    stats["candidate"] += 1
    if not physical_filter(a, groups):
        return
    stats["licensed bits"] += 1
    if max(map(len, groups)) >= 5:
        stats["large stars"] += 1
        if stats["large stars"] == 1:
            print("First large-middle control", a, groups)
    charges = [d - 2 - (d % 2) for d in degrees]
    need = sum(max(0, len(g) - 4 + len(g) % 2) for g in groups)
    # Build the unquotiented bit coordinates and add all row equations,
    # all even nonfree branch zeroes, and all odd equality constraints.
    e = 0
    at = [[] for _ in range(a)]
    row = []
    for g in groups:
        bits = []
        for v in g:
            at[v].append(1 << e)
            bits.append(1 << e)
            e += 1
        row.append(bits)
    for f in range(a):
        assert need <= sum(charges) - charges[f]
        rows = [sum(g) for g in row]
        for i, bits in enumerate(at):
            if i != f:
                rows.extend([bits[0] ^ v for v in bits[1:]] if len(bits) % 2 else bits)
        evens = [g for g in row if len(g) >= 4 and len(g) % 2 == 0]
        if need == sum(charges) - charges[f]:
            assert rank(rows) == e - len(evens)
            stats["saturated roots"] += 1
        for fixed in product(*evens):
            assert rank(rows + list(fixed)) == e
            stats["root and pivot choices"] += 1


def all_small():
    stats = Counter()
    for a in range(2, 5):
        pool = [g for d in range(2, a + 1) for g in combinations(range(a), d)]

        def visit(h, left, groups, a=a, pool=pool):
            if not left:
                evaluate(a, groups, stats)
                return
            for i in range(h, len(pool)):
                w = min(2, len(pool[i]) - 1)
                if left >= w:
                    visit(i, left - w, groups + [pool[i]])

        visit(0, 2 * a - 2, [])
    print("All multirelations through four branches", dict(stats))


def sample():
    stats = Counter()
    rng = Random(506821)
    for _ in range(1700):
        a = rng.randrange(5, 8)
        groups = [tuple(sorted(rng.sample(range(a), rng.randint(5, a))))]
        remaining = 2 * a - 4
        while remaining:
            d = 2 if remaining == 1 or rng.random() < 0.63 else rng.choice([3, 3, 3, 4])
            groups.append(tuple(sorted(rng.sample(range(a), d))))
            remaining -= min(2, d - 1)
        evaluate(a, groups, stats)
    print("Seeded large-middle multirelations", dict(stats))


def local_maps():
    for d in range(2, 21):
        even = [1 ^ (1 << i) for i in range(1, d)]
        gram = [
            sum((((x & y).bit_count() & 1) << i) for i, y in enumerate(even))
            for x in even
        ]
        assert rank(gram) == d - 2 + d % 2
        polar = [((1 << d) - 1) ^ (1 << i) for i in range(d)]
        assert rank(polar) == d - d % 2
        if d >= 4 and d % 2 == 0:
            for f in range(d):
                other = [i for i in range(d) if i != f]
                cols = [(1 << other[0]) ^ (1 << i) for i in other[1:]]
                minor = [
                    sum((((x & y).bit_count() & 1) << i) for i, y in enumerate(cols))
                    for x in cols
                ]
                assert rank(minor) == d - 2
    print("Local spaces and all coordinate complements at arities 2..20")


def polar():
    total = 0
    for d in range(2, 10):
        ones = (1 << d) - 1

        def q(x):
            n = x.bit_count()
            return n * (n + 1) // 2 % 2

        for u, v in product(range(1 << d), repeat=2):
            p = q(u ^ v) ^ q(u) ^ q(v)
            dot = (u & v).bit_count() % 2
            assert p == (dot + u.bit_count() * v.bit_count()) % 2
            if u == ones and d % 2:
                assert not p
            total += 1
    print("Polar identities", total)


if __name__ == "__main__":
    all_small()
    sample()
    local_maps()
    polar()
