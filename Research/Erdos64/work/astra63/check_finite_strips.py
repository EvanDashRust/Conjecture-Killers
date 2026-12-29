"""Ordered contact cuts on a grid and path templates in unit steps."""
from itertools import combinations, product


def disjoint(m):
    return [(a, c) for (a, b), (c, d) in combinations(m, 2)
            if a != c and b != d]


def star(m):
    return len({a for a, _ in m}) <= 1 or len({b for _, b in m}) <= 1


def core(m):
    pairs = disjoint(m)
    if not pairs:
        assert star(m)
        return (100, -100)
    l = min(max(a, b) for a, b in pairs)
    r = max(min(a, b) for a, b in pairs)
    assert star([(a, b) for a, b in m if a < l])
    assert star([(a, b) for a, b in m if a > r])
    return l, r


raw = list(product(range(5), range(3)))
relations = []
for mask in range(1 << len(raw)):
    m = [e for i, e in enumerate(raw) if mask >> i & 1]
    if all((a - c) * (b - d) <= 0 for (a, b), (c, d) in combinations(m, 2)):
        relations.append((disjoint(m), core(m)))
kept = rejected = 0
for (P, (l, r)), (Q, (s, t)) in product(relations, repeat=2):
    if any(max(a, b) < min(c, d) for a, b in P for c, d in Q):
        rejected += 1
        continue
    assert max(l, s) >= min(r, t)
    kept += 1
print("opposite relations", len(relations), "two-target tests", kept, rejected)


def seq(i, j):
    d = 1 if j >= i else -1
    return list(range(i, j + d, d))


def walk(p, edges, closed):
    assert all(tuple(sorted((x, y))) in edges for x, y in zip(p, p[1:]))
    assert (p[0] == p[-1]) == closed
    assert len(set(p)) == len(p) - int(closed)


cases = 0
for n in range(1, 8):
    # Ordered paired segments [A,A+n+1] and [B-n-1,B] in a longer path.
    a = 4
    m = a + n + 4
    b = m + n + 4
    t = b + 4
    edges = {(i, i+1) for i in range(t)}
    edges.add((2, m))
    for j in range(n + 1):
        for X in combinations(range(1, n + 1), j):
            for Y in combinations(range(1, n + 1), j):
                rungs = [(a+i, b-h) for i, h in zip(X, Y)]
                E = edges.union(rungs)
                for start in (0, 1):
                    side = start
                    p = [2, m]
                    for r in reversed(rungs):
                        p += seq(p[-1], r[side])[1:]
                        side ^= 1
                        p.append(r[side])
                    if side == 0:
                        p += seq(p[-1], 2)[1:]
                    else:
                        p = [0, 1] + p + seq(p[-1], t)[1:]
                    walk(p, E, side == 0)
                    walk([t-i for i in p], {(t-j, t-i) for i, j in E}, side == 0)
                    cases += 2
print("template wirings", cases)
