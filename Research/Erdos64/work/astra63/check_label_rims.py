"""Finite topology probes for label_rims.md. No graph-theorem solver."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import pairwise
from random import Random

RNG = Random(641129)


def edge(a, b):
    assert a != b
    return (min(a, b), max(a, b))


class Model:
    """Negative sites are the named labels. All others are private."""

    def __init__(self, floor):
        self.floor = floor
        self.n = 0
        self.cost = {}

    def sites(self, n):
        start = self.n
        self.n += n
        return list(range(start, start + n))

    def add(self, edges, path, score=1):
        for a, b in pairwise(path):
            e = edge(a, b)
            assert self.cost.setdefault(e, score) == score
            edges[e] += 1

    def delete(self, edges, path):
        for a, b in pairwise(path):
            e = edge(a, b)
            assert edges[e] == 1
            del edges[e]

    def net(self, edges):
        # Each end of an edge at H pays half a visit.
        twice = sum(
            count * (2 * self.cost[e] - self.floor * sum(x < 0 for x in e))
            for e, count in edges.items()
        )
        assert twice % 2 == 0
        return twice // 2

    def audit(self, edges):
        # Decompose independently using first repeated vertex, consuming edges.
        adj = defaultdict(list)
        for (a, b), n in edges.items():
            adj[a].extend([b] * n)
            adj[b].extend([a] * n)
        for x, nb in adj.items():
            assert len(nb) % 2 == 0
            if x >= 0:
                assert len(nb) == 2 and len(set(nb)) == 2
        seen = set()
        keep, tossed, q = 0, 0, 0
        rest = edges.copy()
        while rest:
            path = [next(iter(rest))[0]]
            pos = {path[0]: 0}
            while True:
                a = path[-1]
                b = next(
                    v for v in adj[a]
                    if rest[edge(a, v)] > int(len(path) > 1 and path[-2] == v)
                )
                if b in pos:
                    cyc = path[pos[b] :] + [b]
                    break
                pos[b] = len(path)
                path.append(b)
            score = 0
            count = 0
            for x, y in pairwise(cyc):
                e = edge(x, y)
                score += self.cost[e]
                rest[e] -= 1
                assert rest[e] >= 0
                if not rest[e]:
                    del rest[e]
                if x < 0:
                    count += 1
                else:
                    assert x not in seen
                    seen.add(x)
            assert len(cyc) >= 4 or all(v < 0 for v in cyc)
            if count == 0 and score < self.floor:
                tossed += 1
            elif len(cyc) >= 4:
                keep += score - self.floor * count
                q += 1
        return keep, tossed, q


def base_system(g, segments, num_labels):
    """Randomly distribute the disjoint bins on actual cyclic orders."""
    rng = RNG
    rng.shuffle(segments)
    old = Counter()
    labels = list(range(-num_labels, 0))
    # Different old rims may share multiple labels.
    while segments:
        count = rng.randint(1, len(segments))
        used = rng.sample(labels, rng.randint(0, len(labels)))
        blocks = segments[:count]
        del segments[:count]
        words = []
        for bin_path in blocks:
            words.extend(bin_path)
            words.extend(g.sites(rng.randint(0, 2)))
        # Concentration leaves short complementary arcs elsewhere.
        words.extend(used)
        words.extend(g.sites(g.floor * (1 + len(used))))
        assert len(set(words)) == len(words)
        g.add(old, words + words[:1])
    keep, tossed, _ = g.audit(old)
    assert keep >= g.net(old) and tossed == 0
    return old


def forest_test(number):
    g = Model(32)
    bins = [g.sites(1 + RNG.randint(1, 4)) for _ in range(number)]
    old = base_system(g, bins[:], RNG.randrange(1, 5))
    new = old.copy()
    for i, bin_path in enumerate(bins):
        g.delete(new, bin_path)
        a = bin_path[-1]
        b = bins[(i + 1) % number][0]
        g.add(new, [a, *g.sites(15), b], 2)
    net, tossed, q = g.audit(new)
    assert net >= g.net(old) + (32 - 4) * number
    assert tossed == 0
    return q


def ladder_test(number):
    floor, d = 56, 32
    g = Model(floor)
    k = RNG.randrange(12, 19)
    ladders = [(g.sites(k), g.sites(k)[::-1]) for _ in range(number)]
    old = base_system(g, [x for a, b in ladders for x in (a, b[::-1])], number)
    new = old.copy()
    m = k - 4
    m -= m % 2
    assert m * d > 3 * floor + 2 * (k - 1)
    for i, (a, b) in enumerate(ladders):
        g.delete(new, a)
        g.delete(new, b)
        for j in [0, k - 1]:
            g.add(new, [a[j], *g.sites(d // 2 - 1), b[j]], 2)
        # The first and last inner rungs contribute only label accesses.
        left, right = -(1 + i), -(1 + (i + 1) % number)
        g.add(new, [left, *g.sites(1), a[1]])
        g.add(new, [a[k - 2], *g.sites(1), right])
        cursor = 1
        for j in range(2, 2 + m, 2):
            g.add(new, a[cursor : j + 1])
            g.add(new, [a[j], *g.sites(d // 2 - 1), b[j]], 2)
            g.add(new, [b[j], b[j + 1]])
            g.add(new, [b[j + 1], *g.sites(d // 2 - 1), a[j + 1]], 2)
            cursor = j + 1
        g.add(new, a[cursor : k - 1])
    net, tossed, q = g.audit(new)
    assert tossed <= 2 * number
    assert net > g.net(old)
    return tossed, q


def costs():
    for _ in range(2000):
        cap = RNG.randint(1, 1000)
        lower = upper = score = 0
        for _ in range(RNG.randrange(1, 31)):
            p = RNG.choice([1, RNG.randrange(3, 2001)])
            if p <= cap:
                score += p
                lower += p
                upper += p
            else:
                a = RNG.randrange(1, (p - 1) // 2 + 1)
                score += 1
                lower += a
                upper += 2 * a + 1
        assert lower >= score and 2 * lower - upper <= score
    assert Fraction(199, 100) - 1 - Fraction(79, 80) == Fraction(1, 400)
    assert 2 + 4096 * (Fraction(199, 200) - 1) < -18


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    f = [forest_test(k) for k in range(1, 10) for _ in range(45)]
    data = [ladder_test(k) for k in range(1, 8) for _ in range(50)]
    costs()
    print(f"bin circuit exchanges {len(f)}, retained cycles {sum(f)}")
    print(f"ladder exchanges {len(data)}, retained cycles {sum(q for _, q in data)}")
    print(f"short label-free cycles discarded {sum(n for n, _ in data)}")
    print("signed score words 2000, exponent inequalities 2")
    print("OK")
