"""Actual graph exercise for the two-sweep insertions.

The small deterministic lists are chosen for exhaustive testing. They need
not use the random construction in dense_cycle_subspaces.md.
"""

from collections import Counter
from itertools import product
from random import Random


class Construction:
    def __init__(self):
        self.v = 0
        self.e = 0
        self.edges = {}

    def vertex(self):
        self.v += 1
        return self.v

    def edge(self, x, y, l):
        assert x != y and l > 0
        self.e += 1
        self.edges[self.e] = (x, y, l)
        return self.e

    def switch(self, a, b, c, d, u, v):
        # Two original positions a-b, c-d. When both are active,
        # join a to d and c to b, with two disjoint physical arcs.
        if u == v:
            self.edge(a, d, u)
            self.edge(c, b, u)
            return None
        tag = None
        for _ in range(3):
            x, y = self.vertex(), self.vertex()
            self.edge(a, x, u)
            self.edge(c, y, v)
            h = self.edge(x, y, u ^ v)
            if tag is None:
                tag = h
            a, c = y, x
        self.edge(a, b, u)
        self.edge(c, d, v)
        return tag

    def repeat(self, c, d, label, indices, slots):
        # Consecutive cap marks use distinct seams, even for the
        # same label. They can share an intervening degree-two site.
        if not indices:
            self.edge(c, d, label)
            return
        for i in indices[:-1]:
            new = self.vertex()
            slots[i] = self.edge(c, new, label)
            c = new
        slots[indices[-1]] = self.edge(c, d, label)

    def ordered(self, forms):
        # Supply repeated occurrences grouped in a common order.
        L = sorted(set(forms))
        m = len(L)
        labels = L * 3
        tips = []
        for a in labels:
            x, y = self.vertex(), self.vertex()
            self.edge(x, y, a)
            tips.extend((x, y))
        for j in range(1, len(labels)):
            for q, sites in [(1, range(j - 1, -1, -1)), (0, range(j))]:
                for i in sites:
                    b, d = self.vertex(), self.vertex()
                    self.switch(
                        tips[2 * i], b, tips[2 * j + q], d, labels[i], labels[j]
                    )
                    tips[2 * i] = b
                    tips[2 * j + q] = d
        left, right = [None] * len(forms), [None] * len(forms)
        for i, l in enumerate(labels):
            a, c = tips[2 * i : 2 * i + 2]
            indices = [j for j, w in enumerate(forms) if w == l]
            if i < m:
                self.edge(c, a, l)
            else:
                self.repeat(c, a, l, indices, left if i < 2 * m else right)
        return left, right

    def splice(self, left, right, receiver, reverse):
        out = []
        for a, b, c, flip in zip(left, right, receiver, reverse, strict=True):
            l1, r1, u = self.edges.pop(a)
            l2, r2, test = self.edges.pop(b)
            l3, r3, v = self.edges.pop(c)
            assert u == test and u != v
            if flip:
                l3, r3 = r3, l3
            joint = self.vertex()
            out.append(self.switch(l1, r1, l3, joint, u, v))
            self.switch(l2, r2, r3, joint, u, v)
        return out

    def suppress(self):
        incident = [[] for _ in range(self.v + 1)]
        for i, (x, y, _) in self.edges.items():
            incident[x].append(i)
            incident[y].append(i)
        assert all(len(a) in (2, 3) for a in incident[1:])
        core = [v for v in range(1, self.v + 1) if len(incident[v]) == 3]
        names = {v: i for i, v in enumerate(core)}
        used = set()
        edges = []
        for v in core:
            for i in incident[v]:
                if i in used:
                    continue
                tag = self.edges[i][2]
                y = v
                while True:
                    assert i not in used
                    used.add(i)
                    a, b, l = self.edges[i]
                    assert l == tag and y in (a, b)
                    y = a + b - y
                    if y in names:
                        break
                    a, b = incident[y]
                    i = a + b - i
                edges.append((names[v], names[y], tag))
        assert len(used) == len(self.edges)
        assert 2 * len(edges) == 3 * len(core)
        return len(core), edges


def verify(n, edges, r):
    inc = [[] for _ in range(n)]
    pairs = set()
    for u, v, t in edges:
        assert u != v and t
        p = min(u, v), max(u, v)
        assert p not in pairs
        pairs.add(p)
        inc[u].append((v, t))
        inc[v].append((u, t))
    for row in inc:
        (a, x), (b, y), (c, z) = row
        assert x ^ y ^ z == 0 and len({a, b, c}) == 3 and len({x, y, z}) == 3
    sizes = Counter()
    for assignment in range(1, 1 << r):
        parity = [(assignment & i).bit_count() % 2 for i in range(1 << r)]
        size = sum(parity[l] for _, _, l in edges)
        assert size > 0 and size % 6 == 0
        start = next(u for u, v, t in edges if parity[t])
        old, new = -1, start
        covered = 0
        while True:
            (a, l), (b, m), (c, _) = inc[new]
            choice = a if a != old and parity[l] else b if b != old and parity[m] else c
            old, new = new, choice
            covered += 1
            if new == start:
                break
            assert covered < size
        assert covered == size
        sizes[size] += 1
    return sizes


def test(k, h, seed):
    rng = Random(seed)
    inputs = list(product(range(1, 1 << k), repeat=h))
    rng.shuffle(inputs)
    graph = Construction()
    first, _ = graph.ordered([v[0] for v in inputs])
    current = first
    for j in range(1, h):
        # A positions are sorted by form in each sweep; the physical B
        # contacts may be in quite different order and orientation.
        left, right = graph.ordered([v[j] << (j * k) for v in inputs])
        current = graph.splice(left, right, current, [rng.randrange(2) for _ in inputs])
        for pos, row in zip(current, inputs, strict=True):
            assert graph.edges[pos][2] == sum(row[i] << (k * i) for i in range(j + 1))
    n, edges = graph.suppress()
    hist = verify(n, edges, k * h)
    print(
        "width,groups,rank,marks,order,cycles,minimum,maximum",
        k,
        h,
        k * h,
        len(current),
        n,
        sum(hist.values()),
        min(hist),
        max(hist),
    )


if __name__ == "__main__":
    test(2, 3, 4213)
    test(2, 4, 6432)
    test(3, 2, 7382)
    test(3, 3, 1734)
