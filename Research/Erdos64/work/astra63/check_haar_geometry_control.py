"""Independent local checks for the Haar placements and rotation estimates.

No import from the other verification scripts.  Only the two word
placements are used, and in the noncommutative test we multiply
directly in groups of orders 27, 125, 343, 1331, and 2197.
"""
from itertools import product


def norm(v):
    return max(abs(v[0]), abs(v[1]), abs(sum(v)))


def vector_displacements(w):
    a, b = 0, 0
    seen = ([], [])
    for j, k in enumerate(w):
        seen[j % 2].append((a, b))
        a += (-1) ** j * (k == "1")
        b += (-1) ** j * (k == "2")
    collisions = {
        (c - u, d - v)
        for side in seen for i, (c, d) in enumerate(side) for u, v in side[:i]
    }
    return (a, b), collisions


def abelian():
    # A shortest relation of norm s precludes displacement of norm <s
    # and, by subtraction, all displacements strictly less than s away
    # from that relation up to sign, except the relation itself.
    needed = {
        (a, b) for a, b in product(range(-4, 5), repeat=2)
        if 2 <= norm((a, b)) <= 4
    }
    total = len(needed)
    for n in (4, 8):
        for w in product("012", repeat=n):
            if any(w[i] == w[i - 1] for i in range(n)):
                continue
            v, diffs = vector_displacements(w)
            assert any(v)
            if v not in needed or (n == 4) != (norm(v) == 2):
                continue
            if all(any(0 < norm((u - h * v[0], z - h * v[1])) < norm(v)
                       for h in (0, 1, -1)) for u, z in diffs):
                needed.remove(v)
    assert not needed
    v, diffs = vector_displacements("1212102120210102")
    assert v == (0, 0) and all(0 < norm(u) <= 3 for u in diffs)
    print("Abelian shortest-relation signs and placements tested", total)


def check_group(elements, mul, first, pairlist):
    def inv(x):
        return next(y for y in elements if mul(x, y) == first)

    def cube(x):
        return mul(x, mul(x, x))

    def simple(word, b):
        vertices = []
        site = first
        for ch in word:
            vertices.append((site, b))
            site = mul(site, choices[b][int(ch)])
            b ^= 1
        return (site, b) == vertices[0] and len(set(vertices)) == len(word)

    exceptional = lobes = 0
    for x, y in pairlist:
        if mul(x, y) == mul(y, x):
            continue
        if cube(x) == first and cube(y) != first:
            x, y = y, x
        choices = ((first, x, y), (first, inv(x), inv(y)))
        if len(elements) == 27 and cube(x) == first:
            assert cube(y) == first == cube(mul(x, inv(y)))
            assert simple("0120121201012101", 0)
            exceptional += 1
        else:
            if len(elements) == 27:
                left, path, right, side = "012012", "12", "010101", 1
            else:
                left, path, right, side = "012012", "10", "201201", 0
            assert any(simple(left + path + w + path[::-1], side)
                       for w in (right, right[::-1]))
            lobes += 1
    print("Order", len(elements), "exceptional words", exceptional, "two lobes", lobes)


def groups():
    for p in (3, 5, 7, 11, 13):
        def mul(a, b):
            return ((a[0] + b[0]) % p, (a[1] + b[1]) % p,
                    (a[2] + b[2] + a[0] * b[1]) % p)

        H = list(product(range(p), repeat=3))
        pairs = product(H, repeat=2) if p == 3 else [((1, 0, 0), (0, 1, 0))]
        check_group(H, mul, (0, 0, 0), pairs)

    def affine(a, b):
        return ((a[0] + 4 ** a[1] * b[0]) % 9, (a[1] + b[1]) % 3)

    H = list(product(range(9), range(3)))
    check_group(H, affine, (0, 0), product(H, repeat=2))


def rotations():
    # Direct finite endpoint arithmetic as a check on the all-r proof.
    for r in range(121, 5001):
        i = w = 1
        while w < r + 2 * i:
            v = w + 1
            u = (v + 1) // 2 if i <= 9 else v // 4
            q, z = divmod(2 * r, u + v)
            assert r - 2 * i > q * u + min(u, z)
            i += 1
            w += u
        assert i <= r // 9
        for M in (8 * r + 1, max(8 * r + 8, r * r // 32)):
            for offset, gap, a, y in ((2, 2, r - 2 * i, 2 * w),
                                       (4, 4, (r + 1) // 2, 0)):
                q = r // 9 if gap == 2 else max(21, r // 8)
                J = q + offset - 1
                assert 2 * J <= a
                low, high = M - 4 * r, M - 1
                start = high - (a - 1) * gap
                u = q + offset
                jump = u * start + gap * u * (u - 1) // 2
                jump -= q * high - gap * q * (q - 1) // 2
                assert jump <= y + gap
                width = y + (a - 2 * J) * low + gap * (a * (a - 1) // 2 - J * (J - 1))
                assert width >= M
                if gap == 4:
                    width = r * low + 2 * r * (r - 1) - 2 * J * M
                assert width >= M and 3 * width >= (r + 3) * (M + 2)
    print("Rotation endpoints checked for r = 121 through 5000")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    abelian()
    groups()
    rotations()
