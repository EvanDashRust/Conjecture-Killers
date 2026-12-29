"""Finite controls for no_raw_prices.md. Pure Python 3.10+.
This is not a verification of the input graph theorems or a graph census.
"""

from collections import Counter
from itertools import product, combinations
from random import Random
from math import gcd, log2

rng = Random(44137)


def residue_width(Y):
    d = max(Y)
    residues = {0}
    for k in range(1, d + 1):
        residues = {(t + y) % d for t in residues for y in Y}
        if len(residues) == d:
            return k
    raise AssertionError


def additive():
    checks = Counter()
    for d in range(1, 9):
        for bits in range(1 << (d - 1)):
            Y = [0, d] + [j + 1 for j in range(d - 1) if bits >> j & 1]
            if gcd(*Y) != 1:
                continue
            k = residue_width(Y)
            b = 2 * k * d
            # Very structured sets, including thin residue profiles, long
            # residue strands, one omitted class and large one-sided holes.
            for _ in range(32):
                omit = rng.randrange(d + 1)
                starts = [rng.randrange(2 * d + 1) for _ in range(d)]
                num = [
                    rng.randrange(1, 8 * k + 1) if i != omit else 0 for i in range(d)
                ]
                X = {
                    i + d * j
                    for i in range(d)
                    for j in range(starts[i], starts[i] + num[i])
                }
                if X:
                    S = {x + y for x in X for y in Y}
                    gain = len(S) - len(X)
                    if gain <= d:
                        missing = d - len({x % d for x in X})
                        y = [sum(x % d == i for x in X) for i in range(d)]
                        for t in range(d):
                            assert (
                                sum(max(0, y[(i - t) % d] - y[i] - k) for i in range(d))
                                <= k * missing
                            )
                    if len(X) > b:
                        assert gain >= d
                        if max(X) - min(X) + 1 - len(X) > b:
                            assert gain > d
                    checks["structured"] += 1
            for scale in range(1, 6):
                starts = [i // scale for i in range(d)]
                X = {i + d * j for i in range(d) for j in range(starts[i], 10 * d + 1)}
                S = {x + y for x in X for y in Y}
                gain = len(S) - len(X)
                holes = max(X) - min(X) + 1 - len(X)
                assert gain >= d and (gain > d or holes <= b)
                if gain == d:
                    checks["tight"] += 1
            if d <= 5:
                for m in range(1, (1 << 15), 2):
                    if m.bit_count() <= b:
                        continue
                    out = 0
                    for y in Y:
                        out |= m << y
                    gain = out.bit_count() - m.bit_count()
                    assert gain >= d
                    if m.bit_length() - m.bit_count() > b:
                        assert gain > d
                    checks["exhaustive"] += 1
    print("additive", dict(checks))


class Network:
    def __init__(self):
        self.n = 0
        self.edges = []

    def site(self):
        self.n += 1
        return self.n

    def link(self, a, b, w):
        assert w >= 1
        while w > 1:
            t = self.site()
            self.edges.append((a, t))
            a = t
            w -= 1
        self.edges.append((a, b))

    def lengths(self):
        adj = [set() for _ in range(self.n + 1)]
        for a, b in self.edges:
            assert a != b and b not in adj[a]
            adj[a].add(b)
            adj[b].add(a)
        out = set()
        # Every cycle meets a branching site. Use that minimum as root.
        for i, lst in enumerate(adj):
            if len(lst) < 3:
                continue

            def walk(v, prev, n, seen):
                for w in adj[v]:
                    if w == prev:
                        continue
                    if w == i:
                        out.add(n + 1)
                    elif w not in seen and (w > i or len(adj[w]) == 2):
                        walk(w, v, n + 1, seen | {w})

            walk(i, 0, 0, {i})
        return out


def clocks():
    counts = Counter()
    for modes in product([0, 1, 2], repeat=5):
        g = Network()
        a = g.site()
        b = g.site()
        g.link(a, b, 2)
        layers = []
        for kind in reversed(modes):
            if rng.randrange(2):
                a, b = b, a
            P = rng.choice([[1], [2, 3], [3, 5], [4, 7]])
            if not kind:
                s = g.site()
                t = g.site()
                g.link(s, a, 1)
                g.link(b, t, 1)
                for p in P:
                    g.link(s, t, p)
                layers.append((2, 0, 0, P))
            else:
                # K4 open at st, g=sx is the child, sz opposite.
                # The advance uses tx. The alternative uses tz and zx.
                l = rng.randrange(2)
                r = rng.randrange(2)
                s = g.site() if l else a
                x = g.site() if r else b
                if l:
                    g.link(s, a, 1)
                if r:
                    g.link(b, x, 1)
                t = g.site()
                z = g.site()
                h = rng.randint(1, 3)
                dh = rng.randint(1, 2)
                tz = rng.randint(1, h + dh - 1)
                zx = h + dh - tz
                g.link(t, x, h)
                g.link(t, z, tz)
                g.link(z, x, zx)
                for p in P:
                    g.link(s, z, p)
                extra = tz if kind == 1 else zx
                hit = 0 if kind == 1 else h
                layers.append((l + r + h, dh, hit, [p + extra for p in P]))
                counts["zero interfaces"] += 2 - l - r
            a, b = s, t
        costs = g.lengths()
        layers.reverse()
        offsets = []
        F = 0
        for m, dh, j, P in layers:
            offsets.append(F + j)
            F += m
        for i, j in combinations(range(len(layers)), 2):
            changes = {0}
            for m, dh, p, Q in layers[i + 1 : j]:
                changes |= {v + dh for v in changes}
            need = {
                x + y + offsets[j] - offsets[i] + h
                for x, y, h in product(layers[i][3], layers[j][3], changes)
            }
            assert need <= costs
            counts["pairs"] += 1
            counts["prices"] += len(need)
            if offsets[i] == offsets[j]:
                counts["ties"] += 1
    print("clock", dict(counts))


def reflections():
    # A nontrivial common reflection pattern. For each of three positions
    # choose opposite periodic half assignments. Forbid the reflected mate.
    stats = Counter()
    for p in [32, 64, 128]:
        for _ in range(300):
            i, q, k = sorted(rng.sample(range(p // 4 + 1), 3))
            r = {v: rng.randrange(p, p + p // 2) for v in (i, q, k)}
            A = {}
            for j in (i, q, k):
                A[j] = {a for a in range(1, r[j] + 1) if rng.randrange(2)}
                for t, V in A.items():
                    if j != t:
                        A[j] -= {2 * p - (j - t) - x for x in V}
            gap = {}

            def neg(j):
                return {x - j for x in A[j]}

            def pos(j):
                return {2 * p - j - x for x in A[j]}

            for j in (i, q, k):
                gap[j] = max(
                    t - 2 * sum(v > r[j] - t for v in A[j]) for t in range(r[j] + 1)
                )
            for j, l in ((i, q), (i, k), (q, k)):
                assert not neg(j) & pos(l)
                D = set(range(2 * p - r[l] - l, r[j] - j + 1))
                assert 2 * len(D - neg(j) - pos(l)) <= gap[j] + gap[l]
            wrong = 0
            for d in range(1, min(q - i, k - q) + 1):
                x = p - q + d
                y = p - q - d
                assert (x in pos(q)) == (y in neg(q))
                if (x in neg(i)) == (y in neg(i)):
                    wrong += 1
                stats["comparisons"] += 1
            assert wrong <= sum(gap.values())
    print("reflections", dict(stats))


if __name__ == "__main__":
    additive()
    clocks()
    reflections()
