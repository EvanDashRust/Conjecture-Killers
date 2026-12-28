"""Adversarial scope checks for near_cover_audit.md. Python stdlib."""
from itertools import combinations


def paths(edges, start, end):
    adj = {}
    for i, (a, b) in enumerate(edges):
        adj.setdefault(a, []).append((b, i))
        adj.setdefault(b, []).append((a, i))

    def visit(v, V, E):
        if v == end:
            yield E
            return
        for w, i in adj[v]:
            if w not in V:
                yield from visit(w, V | {w}, E | {i})
    return list(visit(start, {start}, set()))


def lens(edges, a, b):
    return {len(p) for p in paths(edges, a, b)}


def cycles(edges):
    return {h + 1 for i, (u, v) in enumerate(edges)
            for h in lens(edges[:i] + edges[i + 1:], u, v)}


def ring(m):
    return [(i, (i + 1) % m) for i in range(m)]


def metric_boundary():
    # Quarter points of the bare twelve-cycle pass the numerical metric
    # test but violate fullness of the unmarked sites.
    E = ring(12)
    a, b, c, d = 0, 6, 3, 9
    assert all(min(lens(E, x, y)) == 3 for x in [a, b] for y in [c, d])
    assert lens(E, a, b) == lens(E, c, d) == {6}
    assert cycles(E) == {12}
    print("Nonfull C12: cross distances 3, paired lengths 6")

    # Four equal parallel arms of six edges, each marked at its center.
    E = []
    for start in (2, 7, 12, 17):
        track = [0] + list(range(start, start + 5)) + [1]
        E.extend(zip(track, track[1:]))
    assert cycles(E) == {12}
    assert all(lens(E, x, y) == {6, 12}
               for x, y in combinations((4, 9, 14, 19), 2))
    print("Four-arm control: sum of paired minima can equal 2h without fullness")


def single_region():
    S = ring(6) + [(0, 2)]
    X = paths(S, 3, 5)
    assert {len(p) for p in X} == {2, 3, 4} and set.union(*X) == set(range(7))
    assert cycles(S) == {3, 5, 6}
    assert lens(S, 1, 4) == {3, 4}
    print("C6+02: terminal lengths 2,3,4 and return lengths 3,4")
    tested = 0
    for j in range(5, 14):
        D = 1 << j
        A = list(range(D // 2 + 1, D))
        B = [D // 2 - 3, D - 4]
        prices = {x + y for x in A for y in B}
        assert prices == set(range(D - 2, 2 * D - 4))
        for row in [A, B]:
            assert D < row[0] + row[1] - 2 <= row[-2] + row[-1] - 2 < 2 * D
        for x in prices:
            assert D < x + 3 < x + 4 < 2 * D
            tested += 1
        assert min(prices) + 3 == D + 1
        assert max(prices) + 4 == 2 * D - 1
    print("Literal two-bundle control for D=2^5..2^13, tested prices", tested)


if __name__ == "__main__":
    assert __debug__
    metric_boundary()
    single_region()
