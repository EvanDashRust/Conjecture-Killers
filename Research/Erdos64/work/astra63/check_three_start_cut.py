"""Exhaustive small tests for three_start_cut.md. No dependencies."""

from itertools import combinations
from random import Random

RNG = Random(640315)


def pieces(mask):
    while mask:
        x = mask & -mask
        yield x
        mask ^= x


def subs(mask):
    x = mask
    while x:
        yield x
        x = (x - 1) & mask
    yield 0


def neighborhoods(n, edges):
    row = [0] * n
    for i, j in edges:
        row[i] |= 1 << j
        row[j] |= 1 << i
    closed = [0] * (1 << n)
    for x in range(1, 1 << n):
        bit = x & -x
        closed[x] = closed[x ^ bit] | row[bit.bit_length() - 1] | bit
    return closed


def ranks(closed, targets, removed=0):
    """Vertex separators by direct reachability after each further deletion."""
    keep = (len(closed) - 1) ^ removed
    r = {i: 10**6 for i in subs(keep)}
    for cut in subs(keep):
        seen = targets & keep & ~cut
        while seen != (closed[seen] & keep & ~cut):
            seen = closed[seen] & keep & ~cut
        blocked = keep ^ seen
        r[blocked] = min(r[blocked], cut.bit_count())
    for i in sorted(r, reverse=True):
        for bit in pieces(i):
            r[i ^ bit] = min(r[i ^ bit], r[i])
    return r


def union(values):
    mask = 0
    for x in values:
        mask |= x
    return mask


def build_cut(closed, a, x, stats):
    whole = len(closed) - 1
    d = x.bit_count()
    r0 = union(
        u for u in subs(whole ^ a)
        if (closed[u] | x).bit_count() - u.bit_count() == d
    )
    j = whole ^ r0
    y = (closed[r0] | x) & j
    assert y.bit_count() == d

    def g(u):
        return (closed[u] & j & ~u & ~y).bit_count() - (u & y).bit_count()

    assert all(g(u) >= 1 for u in subs(j & ~a) if u)
    eligible = [u for u in subs(j & ~a) if g(u) == 2]
    bags = []
    for u in subs(j & ~a):
        if g(u) != 1 or not u & y:
            continue
        if not any(u & b == u for b in bags):
            assert all(not u & b for b in bags)
            bags.append(u)
    c = union(bags)
    stats[0] += bool(c)
    for bit in pieces(y & ~c):
        row = union(u for u in eligible if bit & u)
        stats[1] += bool(row)
        assert g(row) in (0, 2)
        c |= row
    z_seen = 0
    for b in bags:
        z = closed[b] & j & ~b & ~y
        assert z.bit_count() == (b & y).bit_count() + 1
        assert not z & (union(bags) | z_seen)
        z_seen |= z
        for bit in pieces(z):
            row = union(u for u in eligible if bit & u and u & b == b)
            stats[2] += bool(row)
            assert g(row) in (0, 2)
            c |= row
    assert g(c) <= 3 * d
    cut = y | (closed[c] & j & ~c)
    assert cut.bit_count() <= 5 * d
    stats[3] += bool(r0)
    return cut


def check_target(closed, a, stats, xlist=None):
    rk = ranks(closed, a)
    after = {0: rk}
    for x in (rk if xlist is None else xlist):
        d = x.bit_count()
        if not d or rk[x] != d:
            continue
        cut = build_cut(closed, a, x, stats)
        if cut not in after:
            after[cut] = ranks(closed, a, cut)
        new = after[cut]
        stats[4] += 1
        stats[5] += cut.bit_count() > d
        stats[6] += (a & ~cut).bit_count() >= 3
        for w in rk:
            if rk[x | w] <= d + 2:
                assert new[w & ~cut] <= 2
                stats[7] += 1


def run():
    stats = [0] * 8
    count = 0
    for n in range(1, 6):
        e = list(combinations(range(n), 2))
        for mask in range(1 << len(e)):
            closed = neighborhoods(n, [edge for i, edge in enumerate(e) if mask >> i & 1])
            count += 1
            for a in range(1, 1 << n):
                if a.bit_count() >= 3:
                    check_target(closed, a, stats)
    print("all labeled graphs through five", count)
    for _ in range(600):
        n = RNG.randint(6, 10)
        prob = RNG.uniform(0.15, 0.85)
        closed = neighborhoods(n, [e for e in combinations(range(n), 2) if RNG.random() < prob])
        a = sum(1 << i for i in RNG.sample(range(n), RNG.randint(3, n - 1)))
        rows = [RNG.randrange(1, 1 << n) for _ in range(15)]
        check_target(closed, a, stats, rows)
    print("additional sampled graphs 600")
    print("bags, free-source unions, boundary unions, nonempty first regions", *stats[:4])
    print("cut constructions, extra sites, residual target size >=3", *stats[4:7])
    print("tested implications", stats[7])
    print("OK")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    run()
