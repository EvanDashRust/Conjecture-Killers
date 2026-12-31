"""Check the obstruction in each elementary abelian intermediate lift.

No group enumeration, matrix library, or import from the generator.
Run with Python 3.10+ and assertions.
"""

import json
from collections import Counter
from functools import cache
from itertools import combinations
from math import gcd
from pathlib import Path


def base(name):
    if name in ("k4", "par", "cube"):
        gen = {"k4": (1, 2, 3), "par": (1, 1, 2), "cube": (1, 2, 4)}[name]
        return (8 if name == "cube" else 4), lambda x, y: x ^ y, gen, (True, True, True)
    d = int(name[1])
    if name == "c4":
        return 4, lambda x, y: (x + y) % 4, (1, 2), (False, False)
    if name.startswith("m"):
        return 2 * d, lambda x, y: (x + y) % (2 * d), (1, d), (False, True)
    assert name.startswith("p")

    def add(x, y):
        return (x % d + y % d) % d + d * ((x // d + y // d) % 2)

    return 2 * d, add, (1, d), (False, True)


def model(name):
    size, add, gs, invol = base(name)
    Edges = []
    for x in range(size):
        for i, g in enumerate(gs):
            y = add(x, g)
            assert x != y
            if not invol[i] or x < y:
                Edges.append((x, y, i + 1))
    follow = {}
    for pos, (x, y, k) in enumerate(Edges, 1):
        follow[x, k] = (y, pos)
        follow[y, k if invol[k - 1] else -k] = (x, -pos)
    shifts = []
    for s in range(size):
        row = []
        for x, y, k in Edges:
            v, pos = follow[add(x, s), k]
            assert v == add(y, s)
            row.append(pos)
        shifts.append(tuple(row))
    return size, len(Edges), follow, shifts


def collision_rows(name, tiles):
    size, n, edge, shifts = model(name)

    def trace(v, V, W):
        seq = [(v, V)]
        for k in W:
            v, pos = edge[v, k]
            d = list(V)
            d[abs(pos) - 1] += 1 if pos > 0 else -1
            V = tuple(d)
            seq.append((v, V))
        return seq

    @cache
    def translates(v):
        out = []
        for row in shifts:
            y = [0] * n
            for k, c in zip(row, v):
                y[abs(k) - 1] = c if k > 0 else -c
            out.append(tuple(y))
        return tuple(sorted(set(out)))

    def diff(a, b):
        return tuple(x - y for x, y in zip(a, b))

    data = []
    for L, M, R in tiles:
        for C in (L, R):
            assert len(C) >= 2 and len(C).bit_count() == 1
            # The two incident labels at each point in a lobe must be distinct.
            for j, k in enumerate(C):
                prev = C[j - 1]
                rev = prev if (0, -prev) not in edge else -prev
                assert k != rev
        assert len(M) >= 1 and (len(L) + len(R) + 2 * len(M)).bit_count() == 1
        zero = (0,) * n
        left = trace(0, zero, L)
        path = trace(0, zero, M)
        right = trace(*path[-1], R)
        assert left[-1][0] == 0 and right[-1][0] == right[0][0]
        closed = (left[-1][1], diff(right[-1][1], right[0][1]))
        visits = left[:-1] + path[1:-1] + right[:-1]
        collisions = set()
        for (x, V), (y, U) in combinations(visits, 2):
            if x != y:
                continue
            v = diff(V, U)
            assert any(v)
            collisions.add(max(v, tuple(-a for a in v)))
        data.append((closed, sorted(collisions), tuple(map(len, (L, M, R)))))
    return n - size + 1, data, translates


def replay(name, tiles):
    rank, tiles, translates = collision_rows(name, tiles)
    special = set()
    used = Counter()

    def run(p):
        # With p=0 work over the rationals and flag every odd pivot or divisor.
        def exclude(m):
            z = abs(m)
            assert z > 0
            while z % 2 == 0:
                z //= 2
            f = 3
            while f * f <= z:
                if z % f == 0:
                    special.add(f)
                    while z % f == 0:
                        z //= f
                f += 2
            if z > 1:
                special.add(z)

        def fix(v):
            if p:
                v = tuple(t % p for t in v)
                if not any(v):
                    return v
                c = pow(next(t for t in v if t), -1, p)
                return tuple(c * t % p for t in v)
            if not any(v):
                return v
            g = gcd(*v)
            exclude(g)
            k = next(t for t in v if t)
            exclude(k)
            if k < 0:
                g = -g
            return tuple(t // g for t in v)

        def step(v, j, b):
            return fix(tuple(x * b[j] - y * v[j] for x, y in zip(v, b)))

        def reduced(H, v):
            for j, b in H:
                if v[j]:
                    v = step(v, j, b)
            return fix(v)

        def extend(H, v):
            for w in translates(v):
                y = reduced(H, w)
                if not any(y):
                    continue
                j = next(i for i, c in enumerate(y) if c)
                C = [(k, step(z, j, y) if z[j] else z) for k, z in H]
                C.append((j, y))
                H = tuple(sorted(C))
            return H

        done = set()

        def prove(H):
            if H in done:
                return
            done.add(H)
            if len(H) > rank - 2:
                return

            @cache
            def zero(v):
                return not any(reduced(H, v))

            for closed, collisions, shape in tiles:
                if all(zero(v) for v in closed) and not any(
                    zero(v) for v in collisions
                ):
                    used[shape] += 1
                    for v in collisions:
                        child = extend(H, v)
                        assert len(child) > len(H)
                        prove(child)
                    return
            raise AssertionError((name, p, H))

        prove(())
        return len(done)

    count = run(0)
    flags = sorted(special)
    for p in flags:
        count += run(p)
    print(
        name,
        "nodes",
        count,
        "tiles used",
        sum(used.values()),
        "exceptional primes",
        flags,
        flush=True,
    )
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    data = json.loads(
        Path(__file__).with_name("nil_lift_tiles.json").read_text(encoding="ascii")
    )
    assert set(data) == {"k4", "cube", "par", "p2", "p3", "p4", "p5", "p6", "m2", "m4", "m5", "m6", "c4"}
    print("Total", sum(replay(k, d) for k, d in data.items()))
