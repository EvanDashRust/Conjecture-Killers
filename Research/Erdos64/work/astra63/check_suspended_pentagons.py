"""Finite controls for suspended_pentagons.md. Python 3.10+."""

from collections import Counter
from itertools import combinations, permutations, product
from functools import reduce


def is_power(n):
    return n >= 4 and n & (n - 1) == 0


def plus(a, b):
    return {x + y for x in a for y in b}


link = {3, 4}
A = {4, 5, 7, 8}
D = {5, 6, 7}
F = set(range(5, 12))
G = A | {9, 10}
S1 = A | set(range(14, 18))
S2 = D | set(range(13, 18))
S3 = set(range(9, 16)) | set(range(19, 25))
B2 = set(range(9, 16))
B3 = set(range(13, 24))


def near(x, y):
    return x // 5 == y // 5 and abs(x - y) in (1, 4)


def graph(n, extra):
    g = {i: {} for i in range(5 * n)}

    def connect(a, b, cost):
        assert a != b and b not in g[a]
        g[a][b] = g[b][a] = cost

    for i, j in combinations(g, 2):
        if near(i, j):
            connect(i, j, {1})
    for a, b in extra:
        connect(a, b, link)
    return g


def passages(g):
    available = [x for x in g if len(g[x]) == 2]

    def walk(x, y, seen):
        if x == y:
            return {0}
        S = set()
        for z, p in g[x].items():
            if z not in seen:
                S.update(plus(p, walk(z, y, seen | {z})))
        return S

    return {(x, y): plus(walk(x, y, {x}), link) for x, y in combinations(available, 2)}


def check_sockets():
    assert set(tuple(sorted(s)) for s in passages(graph(1, [(0, 2)])).values()) == {
        tuple(sorted(F)),
        tuple(sorted(G)),
    }
    cases = Counter()
    for a, b in product(combinations(range(5), 2), permutations(range(5, 10), 2)):
        if near(*a) and near(*b):
            continue
        g = graph(2, list(zip(a, b)))
        for (x, y), s in passages(g).items():
            if x // 5 == y // 5:
                assert (S1 if near(x, y) else S2) <= s
                cases["same"] += 1
            else:
                assert B2 <= s
                cases["one"] += 1
    # Double-double or triple-double at an interior point. Normalize the left
    # pair by dihedral symmetry and include arbitrary right placements.
    for k in (2, 3):
        for right in permutations(range(10, 15), k):
            for left in ((5, 6), (5, 7)):
                for inner in combinations(range(1, 5), 1):
                    a = (0, inner[0])
                    if near(*a) and near(*left):
                        continue
                    for c in combinations(sorted(set(range(1, 5)) - set(a)), k):
                        E = list(zip(a, left)) + list(zip(c, right))
                        if any(
                            near(x, w) and near(z, t)
                            for (x, z), (w, t) in combinations(E, 2)
                        ):
                            continue
                        if near(*left) and any(
                            near(x, y) for x, y in combinations(right, 2)
                        ):
                            continue
                        for (x, y), s in passages(graph(3, E)).items():
                            if x // 5 == y // 5:
                                continue
                            if x < 5:
                                assert S3 <= s
                                cases["center"] += 1
                            else:
                                assert B3 <= s
                                cases["two"] += 1
    print("socket checks", dict(cases))


def check_arithmetic():
    T = {
        "A": A,
        "D": D,
        "F": F,
        "G": G,
        "S1": S1,
        "S2": S2,
        "S3": S3,
        "B2": B2,
        "B3": B3,
    }
    good = ("A", "F", "G", "S1", "S2", "S3")
    S = good[1:]

    def hit(Q):
        return any(is_power(t) for t in Q)

    assert all(hit(reduce(plus, v)) for v in product([A, D], repeat=3))
    assert hit(plus(A, A))
    assert all(8 in plus(T[z], A) or hit(plus(T[z], A)) for z in ("F", "G"))
    for a, b in product([1, 2], [1, 2]):
        for x, y in product([2, 3], repeat=2):
            assert hit(
                set(range(18 + a + b + x + y, 24 + (5 - a) + (5 - b) + x + y + 1))
            )

    for x in S:
        for y in T:
            if not hit(plus(T[x], T[y])):
                assert x in ("S1", "S2") and y in ("A", "D")
    for k in (3, 4):
        tested = 0
        for first, last in product(S, T):
            for other in product(good, repeat=k - 2):
                Z = reduce(plus, [T[z] for z in (first,) + other + (last,)])
                assert hit(Z)
                if k == 4:
                    assert len(Z) == max(Z) - min(Z) + 1 and max(Z) >= 2 * min(Z) - 2
                tested += 1
        print("rounded circuit length", k, "tests", tested)
    for X in (A, D, B2, B3):
        for Y in (A, D):
            Z = plus(X, Y)
            assert len(Z) == max(Z) - min(Z) + 1
    for x in range(1, 25):
        for y in range(2, x):
            assert not is_power(2**x - 2**y + 2)
    print("dyadic pivot arithmetic checked")


if __name__ == "__main__":
    check_arithmetic()
    check_sockets()
