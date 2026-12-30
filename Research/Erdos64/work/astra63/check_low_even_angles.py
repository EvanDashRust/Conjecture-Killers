"""Angular supplement to check_low_even_pressure.py for k=10,14,18,20."""

from functools import lru_cache
from itertools import combinations, product


def verify(k, b, r, E, gaps, count):
    @lru_cache(None)
    def values(letters):
        mask = 1
        for x in letters:
            mask = (mask << (x + 1)) | (mask << (k - x + 1))
        return mask

    def safe(mask):
        assert 0 < mask.bit_length() < 1024
        return not ((mask & -mask).bit_length() - 1) % 2 and not any(
            mask >> p & 1 for p in (4, 8, 16, 32, 64, 128, 256, 512)
        )

    @lru_cache(None)
    def ordinary(letters, c):
        mid = values(letters) << (c * (k // 2 + 1))
        return any(safe((mid << j) | (mid >> j)) for j in range(k // 2))

    @lru_cache(None)
    def joined(letters, c):
        mid = values(letters) << (c * (k // 2 + 1))
        if any(safe(mid << y) for y in range(4, k + 1)):
            return True
        return safe(mid << 3) and safe(mid << (k + 1))

    spacing = 3 if k == 14 else 2

    def placements(F):
        def extend(current, opts):
            yield current
            for i, x in enumerate(opts):
                yield from extend(
                    (*current, x),
                    tuple(
                        y for y in opts[i + 1 :] if y - x >= spacing and y - x in gaps
                    ),
                )

        return list(extend((), tuple(x for x in F if x >= spacing)))

    es = placements(E)
    os = placements(gaps)
    c = max(map(len, es))
    d = 1 + max(map(len, os))
    assert c + d == count
    odd = [(0, *o) for o in os if len(o) == d - 1]
    if k == 14:
        assert odd == [(0, 4, 9), (0, 5, 9), (0, 5, 10)]
    else:
        assert odd == [(0, 2, 4, 6, 8)]

    @lru_cache(None)
    def valid(pos, even):
        D = range(1, b + 1)
        start = 0 if even else 1
        result = []

        def walk(word):
            j = len(word) + start
            if j in pos:
                if even and not any(
                    ordinary(tuple(sorted((*word, v))), 1)
                    for v in D
                    if v not in word[: r - 1]
                ):
                    return
                for h in pos:
                    if h >= j:
                        break
                    if not ordinary(tuple(sorted(word[h + 1 - start :])), 3):
                        return
            if j == max(pos):
                result.append(word)
                return
            for v in D:
                if v in word[1 - r :]:
                    continue
                if len(word) >= r - 1 and not any(
                    (k // 2 - x) % 2 for x in (*word[1 - r :], v)
                ):
                    continue
                walk((*word, v))

        walk(())
        return result

    if k == 14:
        assert all(not valid(O, False) for O in odd)
        print("Length 14, spacing three, three odd placements ruled out")
        return
    O = odd[0]
    right = valid(O, False)
    print("Length", k, "index caps", c, d, "possible odd words", len(right))
    if not right:
        return
    checks = 0
    for A in es:
        if len(A) != c:
            continue
        for shift in range(1, max(A) + 2):
            B = tuple(z + shift for z in O)
            vertices = (0, *A)
            if set(vertices) & set(B):
                continue
            tests = []
            for i, j, l, h in combinations(sorted(vertices + B), 4):
                if sum(x in vertices for x in (i, j, l, h)) % 2:
                    continue
                occ = (*range(i + int(i > 0), j), *range(l + 1, h))
                tests.append((occ, 4 - int(i == 0)))
            for U, V in product(valid(A, True), right):
                W = dict(enumerate(U))
                if any(W.get(i, x) != x for i, x in enumerate(V, shift + 1)):
                    continue
                W.update(enumerate(V, shift + 1))
                # Last shift also represents all entirely separated placements.
                if shift <= max(A) and any(
                    len({W[x] for x in range(i, i + r)}) < r
                    for i in range(max(W) - r + 2)
                    if all(x in W for x in range(i, i + r))
                ):
                    continue
                checks += 1
                if all(
                    joined(tuple(sorted(W[x] for x in occ)), angles)
                    for occ, angles in tests
                ):
                    raise AssertionError((U, V, A, B))
    print("Joint tests", checks)


def ten():
    word = (1, 2, 3, 2, 3)
    for s in range(5):
        for corners, extra in ((1, ()), (2, (2,)), (2, (4,))):
            for q in range(4 if corners == 1 else 2, 31):
                letters = tuple(word[(i + s) % 5] for i in range(q)) + extra
                bits = 1
                for d in letters:
                    bits |= bits << (5 - d)
                w = bits.bit_length() - 1
                c = 6 * (q + corners + len(extra))
                a = (((1 << (w // 2 + 1)) - 1) & ~bits).bit_length()
                u = w - 2 * a
                if u >= 3 and 3 * u >= c:
                    break
                for j in range((c - w) % 2, 5, 2):
                    assert any(
                        (bits >> (x // 2)) & 1
                        for p in (4, 8, 16, 32, 64, 128, 256, 512)
                        for x in (p - c + w - j, p - c + w + j)
                        if x >= 0
                    )
            else:
                raise AssertionError((s, corners, extra))
    print("Length 10 periodic distance tests passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    ten()
    verify(14, 6, 5, (1, 2, 3), (1, 2, 3, 4, 5, 9, 10, 22), 4)
    verify(18, 7, 5, (1, 2, 3), (*range(1, 9), 17), 6)
    verify(20, 7, 4, tuple(range(1, 8)), (*range(1, 9), 15), 8)
