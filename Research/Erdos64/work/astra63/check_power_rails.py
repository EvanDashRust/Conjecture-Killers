"""Small physical tests for power_rails, shared_power_rails and volume_spectrum.

Run with python -B check_power_rails.py. All path searches use unit edges.
These tests exercise identities and special cases, not asymptotic constants.
"""
from itertools import combinations, product


class UnitGraph:
    def __init__(self):
        self.adj = []

    def site(self):
        self.adj.append([])
        return len(self.adj) - 1

    def link(self, a, b, length):
        assert length >= 1 and a != b
        for _ in range(length - 1):
            v = self.site()
            self.adj[a].append(v)
            self.adj[v].append(a)
            a = v
        assert b not in self.adj[a]
        self.adj[a].append(b)
        self.adj[b].append(a)

    def rail(self, n):
        vertices = [self.site() for _ in range(n)]
        for i in range(1, n):
            self.link(vertices[i - 1], vertices[i], 1)
        return vertices

    def lengths(self, s, t):
        out = set()

        def walk(u, mask, d):
            if u == t:
                out.add(d)
                return
            for v in self.adj[u]:
                if (mask >> v) & 1 == 0:
                    walk(v, mask | (1 << v), d + 1)

        walk(s, 1 << s, 0)
        return out


def two_rails():
    # g lies after all four joins on both rails.
    tested = dropped = exchanges = neutral = signatures = triples = 0
    for rows in product(list(product(range(3), (1, 2, 4))), repeat=4):
        sites = [(x, y, p) for x, (y, p) in enumerate(rows)]
        if any(abs(p - q) == u - x + abs(v - y)
               for (x, y, p), (u, v, q) in combinations(sites, 2)):
            dropped += 1
            continue
        tested += 1
        graph = UnitGraph()
        left, right = graph.rail(5), graph.rail(4)
        for i, j, p in sites + [(4, 3, 1)]:
            graph.link(left[i], right[j], p)
        B = graph.lengths(left[0], right[0])
        assert 8 in B
        earlier = None
        saved, maxima = set(), set()
        for x, y, p in sites:
            here = x + y + p
            assert here in B
            if earlier is None or y >= earlier[1]:
                assert here not in maxima
                maxima.add(here)
                earlier = x, y, p
            else:
                u, v, q = earlier
                d = x - u + v - y - p - q
                assert 8 - d in B
                a = here + (u + v + q) + 8 - (8 - d)
                assert a == 2 * (x + v)
                assert not saved or max(saved) < a
                saved.add(a)
                signatures += 1

        for x, y, p in sites:
            inactive = []
            for u, v, q in sites:
                if (u - x) * (v - y) >= 0:
                    continue
                d = abs(x - u) + abs(y - v) - p - q
                assert 8 - d in B
                exchanges += 1
                if d == 0:
                    inactive.append((u, v))
                    neutral += 1
            for (i, j), (u, v) in combinations(inactive, 2):
                if (i - x) * (u - x) > 0:
                    assert j <= v

        for (x, y, p), (u, v, q), (s, t, b) in combinations(sites, 3):
            if y > v > t:
                a1 = p + q + y - v - u + x
                a2 = q + b + v - t - s + u
                a3 = p + b + y - t - s + x
                assert a1 + a2 - a3 == 2 * q
                triples += 1
    assert tested + dropped == 9 ** 4
    assert min(tested, dropped, exchanges, neutral, signatures, triples) > 0
    print("private systems, dropped, exchanges, neutral, signatures, triples")
    print(tested, dropped, exchanges, neutral, signatures, triples)


def trees():
    # Double stars with X feet 0..3 and Y foot 4, including the star
    # as a degenerate branch allocation. Geodesic spacings on X.
    count = turns = 0
    for mask in range(16):
        branch = [(mask >> i) & 1 for i in range(4)] + [0]
        for arm in product((1, 2), repeat=5):
            for step in (1, 2):
                def dist(i, j):
                    return arm[i] + arm[j] + step * (branch[i] != branch[j])

                loc = [0]
                for i in range(4):
                    loc.append(loc[-1] + dist(i, i + 1))
                g = UnitGraph()
                rail = g.rail(loc[-1] + 1)
                hubs = [g.site(), g.site()]
                g.link(*hubs, step)
                for i, x in enumerate(loc):
                    g.link(rail[x], hubs[branch[i]], arm[i])
                K = {loc[-1] - v for v in g.lengths(rail[0], rail[-1])}
                assert min(K) == 0
                h = UnitGraph()
                X = h.rail(loc[3] + 1)
                y = h.site()
                hubs = [h.site(), h.site()]
                h.link(*hubs, step)
                for i in range(5):
                    h.link(X[loc[i]] if i < 4 else y, hubs[branch[i]], arm[i])
                U, V = h.lengths(X[0], X[-1]), h.lengths(X[0], y)
                assert len(V) >= 4
                D = []
                for i in range(1, 4):
                    u = dist(0, i) + loc[3] - loc[i]
                    v = loc[i] + dist(i, 4)
                    assert u in U and v in V
                    assert loc[i] - dist(0, i) in K
                    D.append(u - v)
                    turns += 1
                assert all(u > v for u, v in zip(D, D[1:]))
                count += 1
    print("shared trees, direct turns", count, turns)


def sums():
    from math import gcd
    counts = [0, 0]
    for width in range(1, 10):
        for mask in range(1 << (width - 1)):
            B = {0, width} | {i + 1 for i in range(width - 1) if mask >> i & 1}
            for bits in range(1, 1 << width):
                A = {0} | {i + 1 for i in range(width) if bits >> i & 1}
                if gcd(*(A | B)) != 1:
                    continue
                a, b = len(A) - 1, len(B) - 1
                q = len({u + v for u in A for v in B}) - 1
                if gcd(*B) == 1:
                    counts[0] += 1
                    assert 2 * q >= 2 * a + min(2 * width, 2 * a + b)
                else:
                    counts[1] += 1
                    assert q >= a + 2 * b
    print("median sumsets, generating and other", *counts)


if __name__ == "__main__":
    assert __debug__
    two_rails()
    trees()
    sums()
