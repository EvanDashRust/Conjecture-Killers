"""Independent checks for the original-core extension. Assertions required."""

from collections import Counter
from itertools import combinations, product
from random import Random

RNG = Random(640129)


def add(g, u, v):
    assert u != v
    g.setdefault(u, set()).add(v)
    g.setdefault(v, set()).add(u)


def induced(g, keep):
    return {v: g[v] & keep for v in keep}


def core(g, starts):
    """Literal enumeration, including trivial starts."""
    out = starts.copy()
    for a in starts:
        pending = [(a, {a})]
        while pending:
            v, path = pending.pop()
            for u in g[v] - path:
                now = path | {u}
                if u in starts:
                    out |= now
                pending.append((u, now))
    return out


def components(g, keep):
    left = keep.copy()
    while left:
        first = left.pop()
        group = {first}
        todo = [first]
        while todo:
            new = left & g[todo.pop()]
            left -= new
            todo.extend(new)
            group |= new
        yield group


def verify_cores():
    configurations = 0
    for n in range(1, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1 << len(edges)):
            g = {u: set() for u in range(n)}
            for i, (u, v) in enumerate(edges):
                if mask >> i & 1:
                    add(g, u, v)
            for bits in range(1, 1 << n):
                initial = {u for u in range(n) if bits >> u & 1}
                d0 = core(g, initial)
                for comp in components(g, set(g) - d0):
                    assert len(set.union(*(g[x] for x in comp)) & d0) <= 1
                h = induced(g, d0)
                for sz in range(1, len(d0) + 1):
                    for subset in combinations(sorted(d0), sz):
                        a = set(subset)
                        assert core(h, a) == core(g, a)
                        configurations += 1
    return configurations


def hits(a, b, y, t):
    low = a + b + y
    high = 2 * (a + b) - 2 * t + y
    return (1 << (low - 1).bit_length()) <= high


def test_four(q, a, g, b, t):
    mask = 0
    for i, j, y in ((0, 1, a), (2, 3, b), (0, 2, a + g), (1, 3, g + b)):
        mask = 2 * mask + hits(q[i], q[j], y, t)
    assert mask
    return mask


def verify_four():
    distribution = Counter()
    for q in product(range(127, 139), repeat=4):
        for a, g, b in product((1, 2), (16, 24, 32), (1, 2)):
            distribution[test_four(q, a, g, b, 3)] += 1
    for _ in range(10000):
        d = 1 << RNG.randint(8, 46)
        q = [RNG.randrange(10**6 * d + 1, 10**8 * d) for _ in range(4)]
        a, b = [RNG.randint(1, d // 128) for _ in range(2)]
        g = RNG.randint(64 * d, 13000 * d)
        distribution[test_four(q, a, g, b, 2 * d + 1)] += 1
    return sum(distribution.values()), len(distribution)


def verify_excursions():
    samples = 0
    visits = 0
    extent = 0
    # A rim on core sites with repeated visits to labels across different rims.
    for _ in range(250):
        n = RNG.randint(16, 50)
        labels = set(range(-RNG.randint(1, 5), 0))
        base = set(range(n))
        g = {}
        for x in base:
            add(g, x, (x + 1) % n)
        nxt = n
        access = {}
        for x in base:
            end = RNG.choice(sorted(labels))
            route = [x]
            for _ in range(RNG.randint(1, 32)):
                route.append(nxt)
                nxt += 1
            route.append(end)
            access[x] = route
            for u, v in zip(route, route[1:]):
                add(g, u, v)
        cut = induced(g, set(g) - labels)
        # The full base is the core, since each exterior path has one attachment.
        for comp in components(cut, set(cut) - base):
            assert len(set.union(*(cut[x] for x in comp)) & base) == 1
        occupied = set()
        a = set()
        for x in range(0, n - 1, 4):
            # Two adjoining internal vertices and two exterior visits.
            c = access[x][::-1] + access[x + 1]
            if c[0] != c[-1]:
                add(g, c[-1], c[0])
                c.append(c[0])
            assert len(set(c[:-1])) == len(c) - 1
            assert all(v in g[u] for u, v in zip(c, c[1:]))
            low = set(c) - labels
            assert not low & occupied
            occupied |= low
            a.update(low & base)
            visits += len(set(c) & labels)
            extent += sum(u not in base or v not in base for u, v in zip(c, c[1:]))
        for x in base - a:
            assert not occupied.intersection(access[x])
        samples += 1
    return samples, visits, extent


def verify_slack():
    tests = 0
    for exponent in (1, 2, 3, 5, 7, 10, 20, 40):
        log_f = 4096 * exponent
        ell = 1 << exponent
        f = 1 << log_f
        first = log_f // 2 + (log_f**4 - 1).bit_length()
        for d in (first, first + 1, (first + log_f) // 2, log_f - 2, log_f - 1):
            D = 1 << d
            k = (D * f) // ((f + D * ell * ell) * d**3)
            assert (k - 84) * D > 3 * f + D // 64 + 2 * 10**6 * ell * D
            tests += 1
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("nested core cases", verify_cores())
    cases, widths = verify_four()
    print("four-access cases", cases, "nonempty witness masks", widths)
    samples, visits, extent = verify_excursions()
    print("rim families", samples, "label visits", visits, "external edge uses", extent)
    print("large-scale slack probes", verify_slack())
    print("OK")
