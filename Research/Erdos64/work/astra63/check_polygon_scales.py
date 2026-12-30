"""Finite controls for unbounded_polygon_scales.md and directed_polygon_scales.md.
Run with Python 3.10+ and assertions enabled. All vertices in the return
test are actual lists of integer site-local labels. A repeated contact
uses a one-vertex passage, never a new edge of length zero.
"""

from fractions import Fraction
from itertools import combinations_with_replacement, pairwise
from math import cos, gcd, pi
from random import Random


def constants():
    assert Fraction(64, 7) * (Fraction(3, 64) + Fraction(66, 1000 * 99)) < Fraction(
        9, 20
    )
    for k in range(100, 1201):
        b = 1 << k
        L = 10**15 * (k + 1)
        N = 1000 * L
        H = 1000 * N
        assert b >= 10**24 * k**3
        assert (H + 5) * 64 * 1000 <= 15 * (10**24 * k**3)
        assert 6 + 64 * 64 + 8 * 10**5 * 64 / b < 34000
        s = N
        v = (2 * s + 2) * b // 32 + 40 * b + (2 * s + 22) * b // 64
        W4 = 15 * s * b // 16 - 12 * b - 16 * b * L
        assert v <= s * b // 8 + 100 * b
        assert W4 >= v + 48 * b * L
        assert W4 >= 40 * b * L
    print("exact size and weight tests k=100..1200 passed")


def fourier():
    count = 0
    for q in range(2, 10):
        w = [[cos(2 * pi * x * y / q) for y in range(q)] for x in range(q)]
        for mask in range(1, 1 << q):
            R = [i for i in range(q) if mask >> i & 1]
            s = len(R)
            avg = 0
            c = [sum(w[t][(u - v) % q] for u in R for v in R) / q for t in range(q)]
            for h in range(q):
                f = sum(1 for i in R if not mask >> ((i + h) % q) & 1)
                assert abs(sum(c[j] * (1 - w[h][j]) for j in range(q)) - f) < 1e-7
                if h % gcd(q, 2) == 0:
                    avg += f * gcd(q, 2) / q
                count += 1
            parity = [sum(1 for x in R if x % 2 == r) for r in (0, 1)]
            expect = (
                s * (1 - s / q) if q % 2 else sum(v * (1 - 2 * v / q) for v in parity)
            )
            assert abs(avg - expect) < 1e-7
            if q % 2 == 0 and min(parity) * 3 >= s:
                assert avg + 1e-7 >= 2 * s * (1 - s / q) / 3
    print("character shift tests", count)


def sums(seq):
    T = {0}
    for h in seq:
        T |= {x + h for x in T}
    return T


def batches():
    tests = 0
    for seq in combinations_with_replacement(range(1, 9), 5):
        T = sums(seq)
        if not all(
            all(a in {x % (2 * q) for x in T} for a in range(0, 2 * q, 2))
            for q in range(1, 5)
        ):
            continue
        S = {x // 2 for x in T if x % 2 == 0}
        M = max(S)
        A, B = set(S), set(S)
        for h in [4, 3, 2, 1, 4, 4, 4, 2] * 3:
            X = A if max(A) <= max(B) else B
            old = len(X)
            X |= {x + h for x in X}
            assert len(X) - old >= h
            W = max(A) + max(B)
            if W >= 5 * M:
                assert set(range(2 * M, W - 2 * M + 1)) <= {x + y for x in A for y in B}
                tests += 1
    print("small divided-batch fill tests", tests)
    assert tests


def online(rng):
    trials = 0
    for mode in range(3):
        for _ in range(5):
            chosen = []
            sets = {q: {0} for q in range(2, 65)}
            for step in range(90):
                x = rng.randrange(64)
                C = 2000 + rng.randrange(20)
                dists = [C - abs(y - x) for y in range(64) if y != x]
                if mode == 1 or (mode == 2 and step < 12):
                    dists = [h for h in dists if h % 2 == 0]
                if mode == 2 and step == 12:
                    dists = [h for h in dists if h % 2 == 1]
                offered = set(rng.sample(dists, 24))

                def loss(h, sets=sets):
                    return sum(
                        1 / len(R | {(x + h) % q for x in R}) for q, R in sets.items()
                    )

                pick = min(offered, key=loss)
                chosen.append(pick)
                for q, R in sets.items():
                    R |= {(x + pick) % q for x in R}
                if all(
                    len(R) == q // gcd(q, 2 if mode == 1 else 1)
                    for q, R in sets.items()
                ):
                    break
            assert all(
                len(R) == q // gcd(q, 2 if mode == 1 else 1) for q, R in sets.items()
            )
            trials += 1
    print("small adaptive residue trials", trials)


def join(*paths):
    out = []
    for p in paths:
        assert p
        if out:
            assert p[0] == out[-1]
            out.extend(p[1:])
        else:
            out.extend(p)
    return out


def length(path):
    return len(path) - 1


def closed(path):
    assert path[0] == path[-1]
    assert len(set(path)) == len(path) - 1
    return length(path)


def returns(rng):
    tests = coincident = 0
    for trial in range(400):
        edges = set()
        fresh = 0

        def add(u, v, edges=edges):
            assert u != v
            edges.add(tuple(sorted((u, v))))

        def vertex():
            nonlocal fresh
            fresh += 1
            return fresh

        def wire(u, v):
            L = [u] + [vertex() for _ in range(rng.randrange(4))] + [v]
            for x, y in pairwise(L):
                add(x, y)
            return L

        def tree(n):
            path = [vertex() for _ in range(n)]
            for x, y in pairwise(path):
                add(x, y)
            return path

        def segment(P, a, b):
            return P[a : b + 1] if a <= b else P[b : a + 1][::-1]

        total = 160
        sites = [tree(rng.randrange(4, 13)) for _ in range(total)]
        # Every second site can have a complementary arc, simulating
        # active polygons. The base path is always along the tree.
        for X in sites[::2]:
            add(X[0], X[-1])
        route = []
        bounds = []
        loc = {}
        for i, X in enumerate(sites):
            a, b = sorted(rng.sample(range(len(X)), 2))
            bounds.append((a, b))
            if route:
                route += wire(route[-1], X[a])[1:-1]
            route += X[a : b + 1]
        loc = {v: i for i, v in enumerate(route)}
        terminal = tree(1 if trial % 3 == 0 else 13)
        records = []
        for j in range(5):
            Y = tree(1 if (trial + j) % 4 == 0 else rng.randrange(3, 12))
            spur = rng.randrange(len(Y))
            exit = rng.randrange(len(terminal))
            tail = wire(Y[spur], terminal[exit])
            buckets = {}
            for i in rng.sample(range(total), 120):
                X = sites[i]
                a, b = bounds[i]
                v = rng.randrange(len(X))
                tip = max(a, min(b, v))
                p = loc[X[tip]]
                y = rng.randrange(len(Y))
                approach = join(segment(X, tip, v), wire(X[v], Y[y]))
                ray = join(approach, segment(Y, y, spur), tail)
                key = p % 2, length(ray) % 2
                buckets.setdefault(key, []).append((i, p, y, approach, ray))
            (p0, e0), row = max(buckets.items(), key=lambda a: len(a[1]))
            row.sort()
            records.append(((p0 + e0 + exit) % 2, row, Y, exit))
        majority = int(sum(t[0] for t in records) >= 3)
        records = [r for r in records if r[0] == majority][:3]
        A = min(records, key=lambda r: r[1][0][0])
        records.remove(A)
        C = max(records, key=lambda r: r[1][-1][0])
        records.remove(C)
        B = records[0]
        n = len(B[1])
        a = A[1][0]
        c = C[1][-1]
        b = B[1][n // 3]
        d = B[1][2 * n // 3]
        assert min(b[0] - a[0], d[0] - b[0], c[0] - d[0]) >= 8
        outer = join(c[4], segment(terminal, C[3], A[3]), a[4][::-1])
        middle = join(b[3], segment(B[2], b[2], d[2]), d[3][::-1])
        P = segment(route, a[1], c[1])
        Q = segment(route, b[1], d[1])
        cycles = [
            join(P, outer),
            join(Q, middle[::-1]),
            join(segment(route, a[1], b[1]), middle, segment(route, d[1], c[1]), outer),
        ]
        for cyc in cycles:
            assert all(tuple(sorted((u, v))) in edges for u, v in pairwise(cyc))
        v, w, z = map(closed, cycles)
        assert not (v % 2 or w % 2)
        assert z == v + w - 2 * (d[1] - b[1])
        assert min(v % 4, w % 4, z % 4) == 0
        tests += 1
        coincident += int(C[3] == A[3] or b[2] == d[2])
    print("nested physical returns", tests, "with coincident contacts", coincident)


if __name__ == "__main__":
    rng = Random(31885374)
    constants()
    fourier()
    batches()
    online(rng)
    returns(rng)
