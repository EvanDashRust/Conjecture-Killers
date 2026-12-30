"""Finite controls for primitive_cycle_subspaces.md, Python 3.10+.

Trace labeled paths of the local module directly, then trace every selected
circuit in a small trivalent graph after independent residue corrections.
This is not a simulation of the large-order concentration or girth proof.
"""

from collections import Counter, defaultdict
from math import gcd

MODULE = [(1, 2, 3), (1, 2, 4), (1, 2), (1, 4), (2, 4), (2, 3), (1, 3)]
DOUBLE = [(1, 2)] * 2


def value(form, x):
    return (form & x).bit_count() & 1


class Graph:
    def __init__(self):
        self.n = 0
        self.edges = []

    def vertex(self):
        self.n += 1
        return self.n

    def edge(self, a, b, label):
        assert a != b and label > 0
        self.edges.append((a, b, label))

    def step(self, tips, forms, ports):
        # One outer vertex per participating channel.
        z = {i: self.vertex() for i in ports}
        for i, j in zip(ports, ports[1:] + ports[:1]):
            self.edge(tips[i], z[j], forms[i])
        if len(ports) == 2:
            i, j = ports
            self.edge(z[i], z[j], forms[i] ^ forms[j])
        else:
            center = self.vertex()
            for i, j in zip(ports, ports[1:] + ports[:1]):
                self.edge(z[j], center, forms[i] ^ forms[j])
        tips.update(z)

    def insert(self, names, operations):
        if not operations:
            return
        assert len(set(names)) == len(names)
        tips = {}
        ends = {}
        forms = {}
        for i, f in enumerate(names, 1):
            j = next(j for j, (_, _, l) in enumerate(self.edges) if l == f)
            tips[i], ends[i], forms[i] = self.edges.pop(j)
        for op in operations:
            self.step(tips, forms, op)
        for i, tip in tips.items():
            self.edge(tip, ends[i], forms[i])

    def length(self, x):
        return sum(value(f, x) for _, _, f in self.edges)

    def visible(self, x):
        adj = defaultdict(list)
        for a, b, f in self.edges:
            if value(f, x):
                adj[a].append(b)
                adj[b].append(a)
        return adj

    def check(self, r):
        labels = defaultdict(list)
        seen = set()
        for a, b, f in self.edges:
            key = tuple(sorted((a, b)))
            assert key not in seen
            seen.add(key)
            labels[a].append(f)
            labels[b].append(f)
        assert len(labels) == self.n
        for a, b, c in labels.values():
            assert a ^ b ^ c == 0 and min(a, b, c) > 0
        lengths = []
        for x in range(1, 2**r):
            adj = self.visible(x)
            assert adj
            a = next(iter(adj))
            u = None
            v = a
            n = 0
            while True:
                b, c = adj[v]
                u, v = v, (c if b == u else b)
                n += 1
                if v == a:
                    break
                assert n <= len(adj)
            assert n == len(adj)
            lengths.append(n)
        return lengths


def local():
    G = Graph()
    forms = {1: 1, 2: 2, 3: 4, 4: 5}
    tips = {i: -i for i in forms}
    for op in MODULE:
        G.step(tips, forms, op)
    for i, f in forms.items():
        G.edge(tips[i], -10 - i, f)
    assert G.n == 18
    costs = []
    for x in range(8):
        adj = G.visible(x)
        visited = set()
        for i, f in forms.items():
            if not value(f, x):
                continue
            u = -i
            (v,) = adj[u]
            while v > 0:
                assert v not in visited
                visited.add(v)
                b, c = adj[v]
                u, v = v, (c if b == u else b)
            assert v == -10 - i
        assert visited == {i for i in adj if i > 0}
        costs.append(len(visited))
    assert costs == [0, 15, 12, 17, 14, 15, 18, 17]
    print("module order", G.n, "identity on all 8 states, added lengths", costs)


def base(r):
    # The two-wire construction, with one gate per exchange (no tripling).
    G = Graph()
    tips = {}
    forms = {}
    for i in range(r):
        tips[2 * i] = tips[2 * i + 1] = -i - 1
        forms[2 * i] = forms[2 * i + 1] = 1 << i
    for j in range(1, r):
        for i in reversed(range(j)):
            G.step(tips, forms, (2 * i, 2 * j + 1))
        for i in range(j):
            G.step(tips, forms, (2 * i, 2 * j))
    for i in range(r):
        G.edge(tips[2 * i], tips[2 * i + 1], 1 << i)
        # suppress the provisional starting cap vertex -i-1
        indexes = [k for k, (a, b, f) in enumerate(G.edges) if -i - 1 in (a, b)]
        (a, b, f), (c, d, q) = [G.edges.pop(k) for k in reversed(indexes)]
        assert f == q
        G.edge(a + b + i + 1, c + d + i + 1, f)
    return G


def global_test():
    r = 13
    G = base(r)
    G.insert([3, 1 << 12], DOUBLE)
    fresh = 3 ^ (1 << 12)
    targets = []
    # Modulo 12, all four residues modulo 4 are represented.
    for i, goal in enumerate((4, 9, 6, 11)):
        u, v, w = [1 << (3 * i + j) for j in range(3)]
        x = u | ((1 << 12) if not i else 0)
        assert not value(fresh, x)
        k = next(k for k in range(4) if (G.length(x) + 15 * k - goal) % 4 == 0)
        G.insert([u, v, w, u ^ w], MODULE * k)
        t = next(t for t in range(3) if (G.length(x) + 4 * t - goal) % 12 == 0)
        G.insert([u, v], DOUBLE * t)
        targets.append((x, goal))
    assert G.n % 4 == 0
    assert Counter(f for _, _, f in G.edges)[fresh] == 2
    lengths = G.check(r)
    assert all(lengths[x - 1] % 12 == goal for x, goal in targets)
    assert gcd(*lengths) == 1
    print(
        "rank",
        r,
        "order",
        G.n,
        "selected simple circuits",
        len(lengths),
        "gcd",
        gcd(*lengths),
        "distinct lengths",
        len(set(lengths)),
    )
    print(
        "four assigned lengths",
        [lengths[x - 1] for x, _ in targets],
        "prescribed residues mod 12",
        [goal for _, goal in targets],
    )
    print(
        "Only the listed words are checked. No girth or dyadic-exclusion claim for the finite test."
    )


if __name__ == "__main__":
    local()
    global_test()
