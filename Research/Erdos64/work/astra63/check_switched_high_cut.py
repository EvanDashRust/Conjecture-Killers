"""Local finite controls for four_high_two_free and switched_high_cut."""

from itertools import combinations, product


def edge(x):
    return x.bit_count() == 2


def dot(x, y):
    return (x & y).bit_count() % 2


def local_plane():
    # direction 1 = 01, direction 2 = direction as listed below
    # T, repeated N, and disjoint N. Extra symbols allow every
    # intersection pattern with outside size up to two.
    checks = 0
    for other in (5, 3, 12):
        plane = (0, 3, other, 3 ^ other)
        for word in range(1 << 8):
            if word.bit_count() % 2:
                continue
            ok = [i for i, m in enumerate(plane) if edge(m ^ word)]
            if other == 5:
                size = (word >> 3).bit_count()
                a = plane.index((word & 7) ^ (7 if size % 2 else 0))
                if size <= 1:
                    assert set(ok) == set(range(4)) - {a}
                elif size == 2:
                    assert ok == [a]
                else:
                    assert not ok
            else:
                assert len(ok) in (0, 1, 2, 4)
                p = dot(word, 3)
                q = dot(word, other)
                if len(ok) == 4:
                    assert p == q == 1
                if len(ok) == 2:
                    diff = ok[0] ^ ok[1]
                    if other == 3:
                        assert diff == 3
                    else:
                        assert diff == {(0, 0): 3, (1, 0): 1, (0, 1): 2}[p, q]
            checks += 1
    print("Triangle and two nonzero edge directions", checks)


def ttn():
    for repeated in (False, True):
        points = [
            (rho, col) for rho in range(4) for col in ((0, 3) if repeated else range(4))
        ]

        def compatible(x, y):
            r = x[0] ^ y[0]
            c = x[1] ^ y[1]
            return c == 3 or r == (3 if c == 0 else c)

        assert not any(
            all(compatible(x, y) for x, y in combinations(q, 2))
            for q in combinations(points, 5)
        )
        assert any(
            all(compatible(x, y) for x, y in combinations(q, 2))
            for q in combinations(points, 4)
        )
    print("TTN projected color cliques at most four")


def cubical():
    # Fix c=01, d=02, all four choices of e modulo symmetry.
    c = 3
    d = 5
    patterns = set()
    for e in (5, 6, 9, 10):
        assert edge(d ^ e) != edge(c ^ d ^ e)
        lam = int(edge(d ^ e))
        for x in range(256):
            if x.bit_count() % 2:
                continue
            lost = [
                (i, j, k)
                for i, j, k in product(range(2), repeat=3)
                if not edge(x ^ (i * c) ^ (j * d) ^ (k * e))
            ]
            if len(lost) != 2 or any(len({u[n] for u in lost}) != 2 for n in (1, 2)):
                continue
            assert tuple(a ^ b for a, b in zip(*lost)) == (lam, 1, 1)
            chi = dot(x, c)
            assert all(chi == j ^ k for _, j, k in lost)
            patterns.add((lam, chi, tuple(lost)))
    valid = 0
    for a, b, e in product(patterns, repeat=3):
        if a[0] != b[0] or b[0] == e[0] or len(set(a[2] + b[2] + e[2])) != 6:
            continue
        assert (a[1], b[1], e[1]) in ((0, 0, 1), (1, 1, 0))
        valid += 1
    assert valid
    print("Admissible cubes with fixed repeated direction", valid)


def final_trim():
    # Quotient by the three common triangle shifts. Enumerate
    # coordinates on three triangle symbols plus two outside sites.
    bits = [u for u in range(32) if u.bit_count() % 2 == 0]
    tri = (0, 3, 5, 6)

    def normalize(row):
        return min(tuple(v ^ w for v in row) for w in tri)

    def scores(row):
        return [sum(edge(v ^ t) for v in row) for t in tri]

    good = {normalize(v) for v in product(bits, repeat=3) if min(scores(v)) >= 2}

    def at(row):
        return [
            tri.index((v & 7) ^ (7 if (v >> 3).bit_count() % 2 else 0)) for v in row
        ]

    checked = 0
    for x, y in combinations(good, 2):
        delta = tuple(i ^ j for i, j in zip(x, y))
        if min(scores(delta)) < 1:
            continue
        ax, ad = at(x), at(delta)
        if len(set(ad)) > 1:
            i, j = next((i, j) for i, j in combinations(range(3), 2) if ad[i] != ad[j])
            assert ax[i] ^ ax[j] not in (0, ad[i] ^ ad[j])
        else:
            k = next(k for k in range(3) if (delta[k] >> 3).bit_count() == 2)
            assert (x[k] >> 3).bit_count() == 1
        checked += 1
    print("Triangle-label translated pairs", checked)


if __name__ == "__main__":
    local_plane()
    ttn()
    cubical()
    final_trim()
