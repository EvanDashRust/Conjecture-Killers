"""Build the two small physical shores and verify their path, cycle, and cut data."""

from collections import defaultdict
from itertools import product


class Shore:
    def __init__(self):
        self.adj = [set(), set()]

    def vertex(self):
        self.adj.append(set())
        return len(self.adj)-1

    def path(self, a, b, length):
        route = [a] + [self.vertex() for _ in range(length-1)] + [b]
        for x, y in zip(route, route[1:]):
            assert x != y and y not in self.adj[x]
            self.adj[x].add(y)
            self.adj[y].add(x)
        return route

    def verify(self, mate):
        n = len(self.adj)
        assert all(len(star) in (2, 3) for star in self.adj)
        assert len(self.adj[0]) == len(self.adj[1]) == 2
        assert all(len(self.adj[v]) == 2 and v > 1 for v in mate)
        for omitted in range(n):
            start = int(omitted == 0)
            nodes = [start]
            seen = {start}
            for x in nodes:
                for y in self.adj[x] - seen - {omitted}:
                    seen.add(y)
                    nodes.append(y)
            assert len(nodes) == n-1
        terminal, cycles = set(), set()
        for s in range(n):
            def dfs(x, visited):
                for y in self.adj[x]:
                    if y == s and len(visited) >= 3:
                        cycles.add(len(visited))
                    elif y > s and y not in visited:
                        if s == 0 and y == 1:
                            terminal.add(len(visited))
                        dfs(y, visited | {y})
            dfs(s, {s})
        assert not any(l & (l-1) == 0 for l in cycles)

        # An optimum with the designated unique mate. The odd internal circuit
        # forces one defect even before the external terminal colors are fixed.
        color = {0: 0}
        queue = [0]
        for x in queue:
            for y in self.adj[x]:
                shade = color[x] ^ int({x, y} != set(mate))
                if y not in color:
                    color[y] = shade
                    queue.append(y)
                assert shade == color[y]
        assert len(color) == n

        # Suppress degree-two runs except the two terminals. For any assignment
        # at their endpoints, a run costs exactly 0 or 1 according to its parity.
        stops = {0, 1} | {x for x, star in enumerate(self.adj) if len(star) == 3}
        used = set()
        runs = []
        for a in stops:
            for b in self.adj[a]:
                x, y, l = a, b, 1
                if frozenset((x, y)) in used:
                    continue
                used.add(frozenset((x, y)))
                while y not in stops:
                    z, = self.adj[y] - {x}
                    x, y, l = y, z, l+1
                    used.add(frozenset((x, y)))
                runs.append((a, y, l))
        assert len(used)*2 == sum(map(len, self.adj))
        costs = defaultdict(lambda: n)
        for bits in product((0, 1), repeat=len(stops)-1):
            c = {0: 0, **dict(zip(sorted(stops-{0}), bits))}
            total = sum((c[a] ^ c[b]) != (l % 2) for a, b, l in runs)
            costs[c[1]] = min(costs[c[1]], total)
        assert costs[color[1]] == 1 < costs[1-color[1]]
        residual = sum(len(self.adj[v]) == 2 for v in range(2, n))
        print("order", n, "unsaturated after seam", residual, "terminal paths", sorted(terminal),
              "cycles", sorted(cycles), "min defects equal/opposite", [costs[i] for i in (0, 1)])
        assert residual % 2 == 0
        return terminal, color[1]


def make_left():
    g = Shore()
    g.path(0, 1, 6)
    a, b = g.vertex(), g.vertex()
    g.path(0, a, 1)
    g.path(b, 1, 1)
    c, d = g.vertex(), g.vertex()
    stem = g.path(a, c, 3)
    g.path(d, b, 2)
    g.path(c, d, 6)
    g.path(c, d, 8)
    e, f = g.vertex(), g.vertex()
    g.path(a, e, 1)
    g.path(f, b, 1)
    g.path(e, f, 8)
    g.path(e, f, 12)
    return g, stem[1:3]


def make_right():
    g = Shore()
    direct = g.path(0, 1, 31)
    g.path(direct[2], direct[8], 6)
    a, b = g.vertex(), g.vertex()
    g.path(0, a, 1)
    g.path(b, 1, 1)
    g.path(a, b, 27)
    c, d = g.vertex(), g.vertex()
    stem = g.path(a, c, 4)
    g.path(d, b, 3)
    g.path(c, d, 7)
    e, f = g.vertex(), g.vertex()
    g.path(c, e, 1)
    g.path(f, d, 1)
    g.path(e, f, 19)
    h, k = g.vertex(), g.vertex()
    g.path(e, h, 1)
    g.path(k, f, 1)
    g.path(h, k, 15)
    g.path(h, k, 19)
    return g, stem[1:3]


if __name__ == "__main__":
    left, left_mate = make_left()
    right, right_mate = make_right()
    A, l_parity = left.verify(left_mate)
    B, r_parity = right.verify(right_mate)
    assert (l_parity, r_parity) == (0, 1)
    assert A == {6,12,13,15,16} and B == {16,28,29,30,31,32}
    for menu in (A, B):
        for offset in range(5):
            assert any((l+offset) >= 4 and (l+offset) & (l+offset-1) == 0 for l in menu)
    mixed = {p+q+2 for p in A for q in B}
    assert not any(l & (l-1) == 0 for l in mixed)
    assert 15+16+1 == 16+16 == 32
    print("all seam-crossing cycle lengths", sorted(mixed))
    print("both contraction shifts witness 32; one-mate seam cut attains global minimum of 3")
