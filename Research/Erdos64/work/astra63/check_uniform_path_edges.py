"""Controls for uniform_path_edges.md and explicit_subcubic_loss.md, Python 3.10+."""

import itertools
from fractions import Fraction
from random import Random

from check_polygon_scales import closed, join


def inequalities():
    for s in range(166, 2049):
        assert 10**32 * (2 * s + 3) * 10**12 < 1 << s
        assert (4 * 10**21 * (2 * s + 1) + 20) * 10**10 <= 2 * 10**32 * s
    for h in range(16, 4097):
        block = h // 16
        assert (h + block - 1) // block + 12 <= 44
        assert (64 * h + block - 1) // block + 12 <= 2200
        assert 2 * block + 2 < h
        assert 31 * h + 256 * 44 * 43 // 2 <= 20000 * h
    assert Fraction(4995, 10000) - Fraction(1, 25) > Fraction(26, 100) * (
        Fraction(11, 10) + Fraction(16, 25)
    )
    b = 1 << 200
    g = 4 * b
    assert b >= 10**50 * 200**2
    z = Fraction(1, 10000)
    assert 9 * z + Fraction(18, g) < (1 - 4 * z - Fraction(8, g)) / 1000
    print("uniform scale and subcubic loss arithmetic passed")


class Arena:
    def __init__(self, rng):
        self.rng = rng
        self.edges = set()
        self.seams = set()
        self.fresh = 0

    def edge(self, u, v, matching=False):
        key = tuple(sorted((u, v)))
        assert u != v and key not in self.edges
        self.edges.add(key)
        if matching:
            self.seams.add(key)

    def tree(self, n):
        out = list(range(self.fresh, self.fresh + n))
        self.fresh += n
        for x, y in itertools.pairwise(out):
            self.edge(x, y)
        return out

    def link(self, u, v, via):
        if not via:
            self.edge(u, v, True)
            return [u, v]
        L = self.tree(self.rng.randrange(2, 7))
        self.edge(u, L[0], True)
        self.edge(L[-1], v, True)
        return [u, *L, v]

    def test_cycle(self, C):
        q = closed(C)
        assert all(
            tuple(sorted((x, y))) in self.edges for x, y in itertools.pairwise(C)
        )
        return q


def short_circuit(rng):
    cases = 0
    for d in range(17):
        for e in range(17):
            for first in [False, True]:
                for last in [False, True]:
                    G = Arena(rng)

                    def piece(k, G=G):
                        seq = G.tree(10)
                        for _ in range(k):
                            L = G.tree(10)
                            G.edge(seq[-1], L[0], True)
                            seq += L
                        return seq[1:-1]

                    X, Y = piece(d), piece(e)
                    A = G.link(X[-1], Y[0], first)
                    B = G.link(Y[-1], X[0], last)
                    C = join(X, A, Y, B)
                    G.test_cycle(C)
                    idx = [
                        i
                        for i, (x, y) in enumerate(itertools.pairwise(C))
                        if tuple(sorted((x, y))) in G.seams
                    ]
                    assert len(idx) == d + e + 2 + int(first) + int(last)
                    idx.append(idx[0] + len(C) - 1)
                    assert sum(y - x - 1 < 9 for x, y in itertools.pairwise(idx)) <= 6
                    cases += 1
    print("shortcut cycles with two labeled or direct links", cases)


def nested(rng):
    tests = 0
    for which in range(8):
        for _ in range(120):
            G = Arena(rng)
            # Eleven path sites with previously used segment labels in between.
            sites = [G.tree(12) for _ in range(11)]
            labels = [G.tree(13) for _ in range(10)]
            points = []
            P = []
            for i, X in enumerate(sites):
                if i:
                    Y = labels[i - 1]
                    G.edge(P[-1], Y[3], True)
                    G.edge(Y[9], X[2], True)
                    points.append((Y, len(P), 3, 9, "used"))
                    P += Y[3:10]
                points.append((X, len(P), 2, 9, "fresh"))
                P += X[2:10]
            Y = [G.tree(12) for _ in range(3)]
            terminal = G.tree(14)
            trees = []
            for j in range(3):
                trees.append(G.link(Y[j][10], terminal[2 + 4 * j], rng.randrange(2)))

            def spoke(j, target, where, G=G, Y=Y, points=points):
                V, loc, a, b, kind = points[target]
                k = rng.choice([0, 1, a + 1, b - 1, b + 1, b + 2])
                x = max(a, min(b, k))
                walk = V[x : k + 1] if x <= k else V[k : x + 1][::-1]
                path = G.link(V[k], Y[j][where], kind == "fresh")
                return loc + x - a, join(walk, path)

            # First-hit tips may lie on used label paths or old site paths.
            l, a = spoke(0, 3 if which & 1 else 2, 3)
            j, b = spoke(1, 7 if which & 2 else 6, 1)
            k, c = spoke(1, 13 if which & 2 else 12, 7)
            r, d = spoke(2, 17 if which & 4 else 16, 4)
            inner = join(b, Y[1][1:8], c[::-1])
            outer = join(
                d,
                Y[2][4:11],
                trees[2],
                terminal[2:11][::-1],
                trees[0][::-1],
                Y[0][3:11][::-1],
                a[::-1],
            )
            x = G.test_cycle(join(P[l : r + 1], outer))
            y = G.test_cycle(join(P[j : k + 1], inner[::-1]))
            z = G.test_cycle(join(P[l : j + 1], inner, P[k : r + 1], outer))
            assert z == x + y - 2 * (k - j)
            if x % 2 == y % 2 == (k - j) % 2 == 0:
                tests += 1
                assert min(x % 4, y % 4, z % 4) == 0
    print(
        "physical label interchanges", 8 * 120, "including parity-aligned tests", tests
    )
    assert tests > 30


if __name__ == "__main__":
    rng = Random(641931)
    inequalities()
    short_circuit(rng)
    nested(rng)
