"""Small finite checks of clustered_tripods.md. Python 3.10+, standard library."""

from itertools import product, permutations, combinations
from math import gcd
from collections import Counter


def join(*parts):
    path = []
    for p in parts:
        assert p and (not path or path[-1] == p[0])
        path += p[1:] if path else p
    assert len(set(path)) == len(path)
    return path


def rail(z, i, j):
    s = 1 if i <= j else -1
    return [(z, x) for x in range(i, j + s, s)]


def price(*paths):
    assert sum(map(len, paths)) == len(set().union(*map(set, paths)))
    return sum(len(p) - 1 for p in paths)


def physical(u, v, w, d, reverse, mode, stats):
    # Scaled integral coordinates. Symmetric arm reversal interchanges s and c.
    if reverse:
        u, v = v, u
    length = (d // 4 + 3) * 4
    ax = 5 * length + 1
    by = 5 * length + 3
    x = {i: (i + 1) * length + 1 for i in range(4)}
    y = {i: ((i + 1) if mode == "cross" else (3 - i)) * length + 3 for i in range(4)}
    y[3] = 3

    def a(i, t):
        return x[i] + d * t

    def arm(i, k):
        ar = u if k == 0 else v if k == 1 else w
        start = ("a", a(i, k)) if k < 2 else ("b", y[i])
        return [start] + [("z", i, k, j) for j in range(1, ar)] + [("center", i)]

    def link(i, k=0):
        return join(arm(i, k), arm(i, 2)[::-1])

    def detour():
        return join(arm(1, 0), arm(1, 1)[::-1])

    def al(i, t):
        return rail("a", 0, a(i, t))

    def ar(i, t):
        return rail("a", a(i, t), ax)

    def bl(i):
        return rail("b", 0, y[i])

    def br(i):
        return rail("b", y[i], by)

    def standard(i, t):
        return join(al(i, t), link(i, t), br(i))

    def inspect(name, b, c, d, a):
        z = [a, b, c, d]
        assert (a - c) % 2 == 0 and (b - d) % 2 == 0
        target = {"u": u, "v": v, "w": w, "extra": u + v - D}[name]
        assert b + d - a - c == 2 * target
        stats[mode] += 1
        return z

    D = d
    if mode == "cross":
        fixed = join(bl(3), link(3)[::-1], ar(3, 0))

        def cost(*parts):
            return price(join(*parts), fixed) - len(fixed) + 1

        f = {(i, t): cost(standard(i, t)) for i in range(3) for t in range(2)}

        def three(ti, tj, tk):
            return cost(
                al(0, ti),
                link(0, ti),
                rail("b", y[0], y[1]),
                link(1, tj)[::-1],
                rail("a", a(1, tj), a(2, tk)),
                link(2, tk),
                br(2),
            )

        def replace(t):
            return cost(
                al(1, 0), detour(), rail("a", a(1, 1), a(2, t)), link(2, t), br(2)
            )

        t0 = f[2, 0]
        g = replace(0)
        z = [
            inspect("u", g, three(1, 1, 0), three(1, 0, 0), t0),
            inspect("v", g, f[1, 0], f[1, 1], t0),
            inspect("w", three(0, 1, 1), replace(1), f[1, 0], f[0, 0]),
            inspect("extra", g, t0, g, t0),
        ]
        base = by + x[0] + y[0] + u + w
    else:
        t0 = price(rail("a", 0, ax), rail("b", 0, by))
        g = price(join(al(1, 0), detour(), ar(1, 1)), rail("b", 0, by))

        def sw(i, ti, j, tj):
            return price(standard(i, ti), join(bl(j), link(j, tj)[::-1], ar(j, tj)))

        z = [
            inspect("u", g, sw(0, 1, 1, 1), sw(0, 1, 1, 0), t0),
            inspect("v", g, sw(1, 0, 2, 0), sw(1, 1, 2, 0), t0),
            inspect("w", sw(0, 0, 1, 1), sw(0, 0, 2, 1), sw(1, 0, 2, 1), g),
            inspect("extra", g, t0, g, t0),
        ]
        base = t0
    if (g - t0) % 2 == 0:
        assert all((p - base) % 2 == 0 for line in z for p in line)
    return z, [u, v, w, u + v - D], base, t0, g


def euclid(a, b):
    if not b:
        return abs(a), int(a > 0) - int(a < 0), 0
    g, x, y = euclid(b, a % b)
    return g, y, x - a // b * y


def combine(data, stats):
    z, values, base, t, g = data
    coeff = [1]
    q = values[0]
    for v in values[1:]:
        q, x, y = euclid(q, v)
        coeff = [a * x for a in coeff] + [y]
    assert q == 1 == sum(x * y for x, y in zip(values, coeff))
    A = B = C = D = 0
    for (a, b, c, d), k in zip(z, coeff):
        if k < 0:
            a, b, c, d = b, a, d, c
        A += a * abs(k)
        B += b * abs(k)
        C += c * abs(k)
        D += d * abs(k)
    n = sum(map(abs, coeff))
    spare = g if (A + t - (n + 1) * base) % 2 else t
    assert (A + spare - (n + 1) * base) % 2 == (C + spare - (n + 1) * base) % 2 == 0
    assert B + D - A - C == 2
    stats["packets"] += 1
    stats["spare correction"] += spare != t


def pattern(perm):
    n = len(perm)
    for i, j, k in combinations(range(n), 3):
        if perm[i] < perm[j] < perm[k] and (
            any(v > perm[k] for v in perm[:i])
            or any(v < perm[i] for v in perm[k + 1 :])
        ):
            return True
    for q in range(1, n):
        x = [v for v in perm[:q] if v >= q]
        y = [v for v in perm[q:] if v < q]
        assert len(x) == len(y)
        assert not any(a < b < c for seq in (x, y) for a, b, c in combinations(seq, 3))
    return False


def main():
    stats = Counter()
    for params in product(range(1, 7), repeat=4):
        g = gcd(*params)
        if g not in (1, 2):
            continue
        stats["gcd " + str(g)] += 1
        for reverse, mode in product(range(2), ["cross", "through"]):
            combine(physical(*(x // g for x in params), reverse, mode, stats), stats)
    print("price tests", dict(stats))
    flags = Counter(
        pattern(perm) for n in range(3, 9) for perm in permutations(range(n))
    )
    print("pivot found", flags[True], "pivot absent", flags[False])


if __name__ == "__main__":
    main()
