"""Exact local controls for complete_adjacency.md. Standard library only."""

from collections import Counter
from itertools import combinations, permutations
from math import comb

C = [(4 + i, 4 + (i + 1) % 6) for i in range(6)]
E = [(0, 9), (0, 6), (0, 3), (1, 8), (1, 5), (1, 3), (2, 7), (2, 4), (2, 3)]
J = E + [(4 + i, 4 + (i + 2) % 6) for i in range(6)]
G = C + [(v, 10 + j) for j, e in enumerate(E) for v in e]


def components(n, edges, holes):
    links = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b and b not in links[a]
        links[a].add(b)
        links[b].add(a)
    left = set(range(n)) - set(holes)
    while left:
        taken = [left.pop()]
        for v in taken:
            for w in links[v] & left:
                left.remove(w)
                taken.append(w)
        yield set(taken)


def geometry():
    terms = set(range(10, 19))
    adj = [set() for _ in range(19)]
    for a, b in G:
        adj[a].add(b)
        adj[b].add(a)
    tally = Counter()
    for i in range(19):
        assert len(adj[i]) == 3 - int(i in terms)
        todo = [(i,)]
        while todo:
            p = todo.pop()
            if len(p) >= 3 and p[1] < p[-1] and i in adj[p[-1]]:
                tally[len(p)] += 1
            for w in adj[p[-1]]:
                if w > i and w not in p:
                    todo.append(p + (w,))
    assert sorted(tally) == [6, 7, 9, 10, 12, 13, 14, 15]
    print("cycles", sorted(tally.items()))
    assert 9 in adj[10] and 8 in adj[9] and 13 in adj[8]
    projected = (0, 6, 4, 2, 7, 5, 1, 3)
    assert all(
        (projected[i - 1], v) in J or (v, projected[i - 1]) in J
        for i, v in enumerate(projected)
    )
    for k in range(3):
        for cut in combinations(range(19), k):
            for block in components(19, G, cut):
                assert len(block & terms) >= 3 - k
        for cut in combinations(range(10), k):
            assert len(list(components(10, J, cut))) == 1
        for cut in combinations(J, k):
            assert len(list(components(10, [a for a in J if a not in cut], []))) == 1
    print("fragment terminal bounds, projection vertex and edge connectivity passed")


def words():
    image = {}
    for v in range(512):
        code = 0
        for j, (a, b) in enumerate(E):
            if v >> j & 1:
                code ^= (1 << a) | (1 << b)
        assert code not in image
        image[code] = v
    linear = Counter()
    supports = Counter()
    f = Counter()
    seen = set()
    for u in range(1024):
        target = 0
        for a, b in C:
            target ^= ((u >> a) & 1) << b
            target ^= ((u >> b) & 1) << a
        v = image[target]
        w = sum((((u >> a) ^ (u >> b)) & 1) << i for i, (a, b) in enumerate(E))
        if u < 512:
            assert w not in seen
            seen.add(w)
            a = (v ^ w).bit_count()
            b = (v & w).bit_count()
            linear[9 - a - b, a, b] += 1
            supports[a + b] += 1
        s = u + (v << 10)
        if all(not ((s >> a) & (s >> b) & 1) for a, b in G):
            assert not v & w
            f[(v | w).bit_count()] += 1
    assert supports[0] == 1 and supports[1] == supports[2] == 0
    print("local linear support", sorted(supports.items()))
    print("enumerator exponents", sorted(linear.items()))
    print("independent", sorted(f.items()))
    return linear, f


def multiply(f, g):
    h = Counter()
    for (i, j, k), a in f.items():
        for (p, q, r), b in g.items():
            h[i + p, j + q, k + r] += a * b
    return h


def power(f, n):
    ans = Counter({(0, 0, 0): 1})
    for _ in range(n):
        ans = multiply(ans, f)
    return ans


def cone_test(F):
    poly = power(Counter({(2, 0, 0): 1, (0, 2, 0): 2, (0, 0, 2): 1}), 9)
    poly.subtract(multiply(F, F))
    # The y>0, x=0 face needs strictness, including when z=0.
    units = [Counter({(1, 0, 0): 1}), Counter({(0, 1, 0): 1}), Counter({(0, 0, 1): 1})]
    transforms = [units[0] + units[1] + units[2], units[1] + units[2], units[2]]
    for case in permutations(range(3)):
        out = Counter()
        for powers, val in poly.items():
            row = Counter({(0, 0, 0): val})
            for rank, ex in zip(case, powers):
                row = multiply(row, power(transforms[rank], ex))
            out.update(row)
        assert all(v >= 0 for v in out.values())
        print("ordered cone", case, "positive terms", sum(v > 0 for v in out.values()))
        if case[1] == 2:
            assert out[0, 18, 0] > 0
            if case[2] == 0:
                assert out[18, 0, 0] > 0
    q = power(Counter({(2, 0, 0): 1, (0, 0, 2): 1}), 9)
    q.subtract(
        multiply(
            Counter({e: v for e, v in F.items() if e[1] == 0}),
            Counter({e: v for e, v in F.items() if e[1] == 0}),
        )
    )
    print("equal-end face", [q[18 - i, 0, i] for i in range(0, 19, 2)])
    assert min(q.values()) >= 0 and q[0, 0, 18] > 0


def independent_test(f):
    d = [
        (comb(9, i // 2) * 2 ** (i // 2) if not i % 2 else 0)
        - sum(f[j] * f[i - j] for j in range(i + 1))
        for i in range(19)
    ]
    co = [a + b for a, b in zip([0] + d, d + [0])]
    print("independent scaled coefficients", co)
    assert all(v >= 0 for v in co) and all(v > 0 for v in co[2:])


def switches():
    # A fixed labelled matching switch by linearity and relabelling.
    sites = list(combinations(range(6), 2))

    def kernel(rows):
        return [u for u in range(64) if all((u & r).bit_count() % 2 == 0 for r in rows)]

    def two_forms(u):
        return ((u ^ (u >> 3)) & 1) + (((u >> 1) ^ (u >> 2)) & 1) * 2

    tried = 0
    for assignment in range(1 << len(sites)):
        rows = [0] * 6
        for j, (a, b) in enumerate(sites):
            if assignment >> j & 1:
                rows[a] |= 1 << b
                rows[b] |= 1 << a
        old = kernel(rows)
        if len({two_forms(u) for u in old}) < 4:
            continue
        tried += 1
        for a, b in [(0, 1), (2, 3), (0, 2), (1, 3)]:
            rows[a] ^= 1 << b
            rows[b] ^= 1 << a
        new = kernel(rows)
        assert len(old) == 4 * len(new)
        assert new == [u for u in old if not two_forms(u)]
    print("rank-lowering switches", tried, "of", 1 << len(sites))
    assert tried > 0


if __name__ == "__main__":
    geometry()
    F, f = words()
    cone_test(F)
    independent_test(f)
    switches()
