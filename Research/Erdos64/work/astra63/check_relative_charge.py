"""Finite controls for relative_trail_radius and external_trail_charge.
These exercise construction, erasure, and charge errors. They neither find
nor assume actual dyadic avoidance. Python 3.10+, standard library.
"""

from collections import defaultdict, Counter
from itertools import combinations, product
from random import Random

rng = Random(6429)


def price_choices():
    # Parent signs and offset, in twice-price units.
    samples = 0
    for b in range(1, 17):
        for repeat in range(8):
            n = rng.randint(512 * b, 600 * b)
            rows = []
            for _ in range(n):
                while True:
                    a, u, c = (rng.randint(1, 21 * b) for _ in range(3))
                    d = 2 + a + c - u
                    if 1 <= d <= 21 * b and (a - c) % 2 == 0:
                        rows.append((a, u, c, d))
                        break
            groups = defaultdict(list)
            for a, u, c, d in rows:
                groups[u - a].append((a, u, c, d))
            base = sum(a + c + 1 for a, u, c, d in rows)
            equiv = sum(a for a, u, c, d in rows) % 2
            low = 0
            high = 0
            paired = 0
            unpaid = 0
            err = 0
            for xs in groups.values():
                while len(xs) >= 2:
                    i = xs.pop()
                    j = xs.pop()
                    ref = i[0] + i[2] + j[0] + j[2] + 2
                    if err * (2 * (i[0] + j[2] + 1) - ref) > 0:
                        i, j = j, i
                    assert i[0] + j[2] + 2 == i[1] + j[3]
                    low += i[0] + j[2]
                    high += i[1] + j[3]
                    err += 2 * (i[0] + j[2] + 1) - ref
                    paired += 1
                if xs:
                    a, u, c, d = xs[0]
                    v = c if err * (a - c) > 0 else a
                    low += v
                    high += v
                    err += 2 * v - a - c
                    unpaid += 1
            assert abs(err) <= 42 * b and err - unpaid == low + high - base
            assert low % 2 == high % 2 == equiv and paired * 2 == high - low
            assert 4 * low + n <= 2 * base <= 4 * high - n
            samples += 1
    print("priced lists", samples)


class Graph:
    def __init__(self, b=1):
        self.b = b
        self.edges = []
        self.weights = []
        self.tariffs = {}

    def add(self, u, v):
        assert u != v
        self.edges.append((u, v))
        self.weights.append(rng.randrange(100 * self.b, 161 * self.b))
        return len(self.weights) - 1, u, v

    def link(self, u, v, j):
        return [self.add(u, ("p", j)), self.add(("p", j), v)]

    def costs(self, E, closed):
        if not E:
            return []
        assert len({e for e, u, v in E}) == len(E)
        res = []
        for i, (e, u, v) in enumerate(E):
            assert {u, v} == set(self.edges[e])
            r = self.weights[e]
            if i + 1 < len(E) or closed:
                f, a, w = E[(i + 1) % len(E)]
                assert v == a and f != e
                key = (v, min(e, f), max(e, f))
                if key not in self.tariffs:
                    self.tariffs[key] = rng.randint(0, 21 * self.b)
                r += self.tariffs[key]
            res.append(r)
        return res


def reverse(E):
    return [(e, v, u) for e, u, v in reversed(E)]


def chain(k, mask, choices, stats):
    g = Graph(rng.choice([1, 3, 7]))
    pos = 0
    A = [0]
    B = []
    for i in range(1, k):
        pos += rng.randint(2, 4)
        A.append(pos)
        pos += rng.randint(2, 4)
        B.append(pos)
    pos += rng.randint(2, 4)
    B.append(pos)
    ids = list(range(pos + 1))
    for i in range(k):
        if (mask >> i) & 1:
            ids[B[i]] = ids[A[i]]
    axis = [g.add(ids[j], ids[j + 1]) for j in range(pos)]
    strands = [[] for _ in range(3)]
    forward = []
    prices = []
    spans = []
    c, d, f = 0, 1, 2
    for i in range(k):
        forward.append(f)
        arcs = {}
        for j, u in enumerate((c, d)):
            arcs[u] = [] if (mask >> i) & 1 else g.link(ids[A[i]], ids[B[i]], (i, j))
            strands[u].extend((i, "arc", e) for e in arcs[u])
        prices.append(sum(g.costs(arcs[c] + reverse(arcs[d]), True)))
        spans.append(sum(g.weights[x] for x, u, v in axis[A[i] : B[i]]))
        left = A[i] if not i else B[i - 1]
        right = B[i] if i + 1 == k else A[i + 1]
        strands[f].extend((i, "f", e) for e in axis[left:right])
        if i + 1 < k:
            if choices[i] & 1:
                c, d = d, c
            strands[d].extend((i, "back", e) for e in reverse(axis[A[i + 1] : B[i]]))
            c, d, f = f, d, c
            if choices[i] & 2:
                c, d = d, c
    assert sorted(e[0] for S in strands for i, t, e in S) == list(range(len(g.edges)))
    cost = []
    for S in strands:
        val = g.costs([e for i, t, e in S], False)
        c = [0] * k
        for (i, t, e), v in zip(S, val):
            c[i] += v
        cost.append(c)
    for l, h in combinations(range(3), 2):
        ref = [cost[l][i] + cost[h][i] for i in range(k)]
        assert all(x <= 2 * (d + w) for x, d, w in zip(ref, spans, prices))
        for p in range(k):
            for q in range(p, k):

                def restrict(j):
                    E = [
                        e
                        for i, t, e in strands[j]
                        if p <= i <= q and (i != q or t != "back")
                    ]
                    if p and forward[p] == j:
                        E = axis[A[p] : B[p - 1]] + E
                    if q + 1 < k and forward[q] == j:
                        E += axis[A[q + 1] : B[q]]
                    if E:
                        assert E[0][1] == ids[A[p]] and E[-1][2] == ids[B[q]]
                    else:
                        assert ids[A[p]] == ids[B[q]]
                    return E

                actual = restrict(l) + reverse(restrict(h))
                w = sum(g.costs(actual, True))
                r = max(100 * g.b, spans[p], spans[q], prices[p], prices[q])
                assert abs(w - sum(ref[p : q + 1])) <= 10 * r
                stats["projected" if actual else "empty"] += 1
    stats["chains"] += 1


def check_chains():
    stats = Counter()
    for k in range(1, 5):
        for mask in range(1 << k):
            for choices in product(range(4), repeat=k - 1):
                chain(k, mask, choices, stats)
    for _ in range(150):
        k = rng.randrange(5, 13)
        chain(k, rng.randrange(1 << k), [rng.randrange(4) for _ in range(k - 1)], stats)
    print("chains", dict(stats))


def check_red():
    stats = Counter()
    for a in range(1, 41):
        for trial in range(10):
            # Each red interval contributes an unused private short tour.
            # Real continuations meet other interval interiors, and zero
            # continuations identify two visits. Two chosen chunks of the same
            # tour have disjoint portions though they may meet at sites.
            g = Graph(rng.randint(1, 5))
            red = [[] for _ in range(a)]
            blue = [[] for _ in range(a)]
            inserts = []
            for i in range(a):
                u = ("l", i)
                v = ("r", i)
                x = ("turn", i)
                z = ("slot", i)
                red[i] = [g.add(u, x), g.add(x, z), g.add(z, v)]
                inserts.append(g.link(x, x, ("insert", i)))
            mode = []
            marks = list(range(a))
            rng.shuffle(marks)
            for i in range(a):
                v = ("r", i)
                u = ("l", (i + 1) % a)
                z = ("slot", marks[i])
                m = rng.randrange(3)
                mode.append(m)
                if m == 0:  # A blue cluster with either kind of connector at each end
                    left = v if rng.getrandbits(1) else ("b1", i)
                    right = u if rng.getrandbits(1) else ("b2", i)
                    if left != v:
                        blue[i] += g.link(v, left, ("start", i))
                    blue[i] += [g.add(left, z), g.add(z, right)]
                    if right != u:
                        blue[i] += g.link(right, u, ("finish", i))
                    stats["zero incidence"] += int(left == v) + int(right == u)
                else:
                    blue[i] = [g.add(v, z), g.add(z, u)]
            labels = [i for i in range(a) if mode[i] == 2]
            if len(labels) > 1:
                stats["multi-chunk tours"] += 1
                for i, j in zip(labels, labels[1:] + labels[:1]):
                    g.link(blue[i][-1][2], blue[j][0][1], ("reserve", i))
            assert max(Counter(v for f in g.edges for v in f).values()) <= 4
            trail = sum((r + s for r, s in zip(red, blue)), [])
            base = sum(g.costs(trail, True))
            for i in range(a):
                idx = next(
                    j + 1 for j, (e, p, q) in enumerate(trail) if q == ("turn", i)
                )
                trail = trail[:idx] + inserts[i] + trail[idx:]
                goal = sum(g.costs(trail, True))
                t = sum(g.costs(inserts[i], True))
                assert t <= 2 * (goal - base) <= 4 * t
                base = goal
                stats["insertions"] += 1
            stats["cycles"] += 1
    print("red", dict(stats))


if __name__ == "__main__":
    price_choices()
    check_chains()
    check_red()
