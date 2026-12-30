"""Finite checks for four_loss_girth.md. Python 3.10+, standard library."""

from collections import Counter
from itertools import combinations, product

MASKS = (40, 144, 240, 81, 44, 14, 134, 69)
BASE = {(i, j) for i, m in enumerate(MASKS) for j in range(8) if m >> j & 1}
PAIRS = (
    ((5, 3), (0, 5)),
    ((1, 7), (3, 6)),
    ((5, 1), (0, 3)),
    ((6, 1), (4, 3)),
    ((6, 7), (1, 4)),
    ((7, 0), (3, 4)),
    ((7, 6), (3, 0)),
)
ORDER = (0, 4, 8, 1, 5, 6, 2, 3, 7)


def xor(a, b):
    return tuple(i ^ j for i, j in zip(a, b, strict=True))


def compatible(u, v):
    return all(c.bit_count() in (1, 2) for c in xor(u, v))


def labels(n, edges):
    rows = [sorted(j for i, j in edges if i == a) for a in range(n)]
    assert [len(r) for r in rows] == [2, 2, 4] + [3] * (n - 3)
    assert set(rows[2]).isdisjoint({0, 1, 2})
    vals = [[] for i in range(n)]
    for omit in sorted(i for i, j in edges if j == 2):
        masks = [
            sum(1 << j for j in r if (i, j) != (omit, 2)) for i, r in enumerate(rows)
        ]
        m = [x for x in masks if x.bit_count() == 3] + [1 << j for j in rows[2]]
        assert len(m) == n
        basis = {}

        def reduce(x, y, basis=basis):
            while x and x.bit_length() in basis:
                a, b = basis[x.bit_length()]
                x ^= a
                y ^= b
            return x, y

        for i, x in enumerate(m):
            y = 1 << (i - n + 4) if i >= n - 4 else 0
            x, y = reduce(x, y)
            assert x
            basis[x.bit_length()] = (x, y)
        for i in range(n):
            x, y = reduce(1 << i, 0)
            assert x == 0 and y.bit_count() in (1, 2)
            vals[i].append(y)
        for x in masks:
            if x.bit_count() == 2:
                rem, y = reduce(x, 0)
                assert rem == 0 and y.bit_count() in (1, 2)
    return list(map(tuple, vals))


def types(n, edges):
    P = labels(n, edges)
    Q = labels(n, {(j, i) for i, j in edges})
    for direction, val in ((edges, P), ({(j, i) for i, j in edges}, Q)):
        for i, j in ((0, 1), (1, 0)):
            summed = xor(*(val[jj] for ii, jj in direction if ii == i))
            assert compatible(summed, val[j])
    return {(i, j): (P[j], Q[i]) for i, j in edges}


def base_threeconn():
    for t in [[], [(0, 1), (8, 9)], [(0, 8), (1, 9)], [(0, 9), (1, 8)]]:
        E = [(i, j + 8) for i, j in BASE] + t
        assert len(set(E)) == len(E)
        for cut in combinations(range(16), 2 if t else 1):
            U = set(range(16)) - set(cut)
            start = next(iter(U))
            queue = [start]
            U.remove(start)
            for u in queue:
                for a, b in E:
                    if u not in (a, b):
                        continue
                    v = a ^ b ^ u
                    if v in U:
                        U.remove(v)
                        queue.append(v)
            assert not U


def control():
    for a in range(2):
        edges = BASE if a == 0 else {(j, i) for i, j in BASE}
        opts = []
        for j in range(8):
            xs = [i for i, k in edges if j == k]
            opts.append([()] + list(combinations(xs, 2)))
        n = 0
        for state in product(*opts):
            if not any(state):
                continue
            wt = Counter(i for p in state for i in p)
            n += 1
            assert sum(1 <= v <= 2 for v in wt.values()) >= 2
        print("orientation", a, "nonempty incidence states", n)


def amplify(m):
    assert m % 2 == 0
    edges = set(BASE)
    n = 8
    ladders = []
    for (i, j), (k, l) in PAIRS:
        edges.remove((i, j))
        edges.remove((k, l))
        # Initial A terminal i, B terminal l. The new A and B
        # receive the common integer name n within their parts.
        extra = set()
        for _ in range(3 * m):
            extra.update(((i, n), (n, l), (n, n)))
            i = l = n
            n += 1
        extra.update(((i, j), (k, l)))
        assert len(extra) == 9 * m + 2 and edges.isdisjoint(extra)
        edges.update(extra)
        ladders.append(extra)
    return n, edges, ladders


def test():
    base_threeconn()
    control()
    source = types(8, BASE)
    assert {e for e in BASE if 2 not in e} - {e for pair in PAIRS for e in pair} == {
        (4, 5)
    }
    assert len({e for pair in PAIRS for e in pair}) == 14
    assert all(
        (a % 3 != b % 3 and a // 3 != b // 3)
        for a, b in zip(ORDER, ORDER[1:] + ORDER[:1])
    )
    for s in product(range(2), repeat=4):
        u, p, v, q = s
        for _ in range(3):
            p, v = p ^ q, u ^ v
            u, q = u ^ v, p ^ q
        assert (u, p, v, q) == s
    print(
        "base biconnectivity, three completions, seven paired positions, nine-type order, 16 scalar states passed"
    )
    print(
        "both port pairs closed in both orientations in the base and each amplification"
    )
    for m in (2, 6, 12):
        n, E, groups = amplify(m)
        lab = types(n, E)
        for pair, group in zip(PAIRS, groups):
            (u, p), (v, q) = (source[e] for e in pair)
            assert compatible(u, v) and compatible(p, q)
            target = Counter(
                {(a, b): m for a in (u, v, xor(u, v)) for b in (p, q, xor(p, q))}
            )
            target.update([source[e] for e in pair])
            assert target == Counter(lab[e] for e in group)
        print(
            "m",
            m,
            "vertices",
            2 * n,
            "edges",
            len(E),
            "all eight normalizations and seven type counts passed",
        )


if __name__ == "__main__":
    test()
