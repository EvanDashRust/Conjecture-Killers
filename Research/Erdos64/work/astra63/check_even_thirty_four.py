"""Arithmetic checks for even_thirty_four.md. Python 3.10+ with assertions enabled."""

from functools import lru_cache
from itertools import combinations, permutations

k = 34
D = range(1, 15)


@lru_cache(300000)
def vals(ds):
    mask = 1
    for d in ds:
        mask = (mask << (d + 1)) | (mask << (35 - d))
    return mask


def safe(t):
    assert t.bit_length() < 2048
    return not ((t & -t).bit_length() - 1) % 2 and not any(
        t >> p & 1 for p in (4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048)
    )


@lru_cache(300000)
def ordinary(ds, c):
    t = vals(ds) << (18 * c)
    return any(safe((t << j) | (t >> j)) for j in range(17))


@lru_cache(500000)
def joined(ds, c):
    t = vals(ds) << (18 * c)
    return any(safe(t << x) for x in range(4, 35)) or (
        c > 0 and safe(t << 3) and safe(t << 35)
    )


def key(*a):
    return tuple(sorted(sum(a, ())))


@lru_cache(None)
def extends(A):
    return tuple(d for d in D if d not in A and ordinary(key(A, (d,)), 1))


def initial():
    widths = []
    for ds in combinations(D, 8):
        s = 1
        for d in ds:
            s |= s << (17 - d)
        w = s.bit_length() - 1
        widths.append(w - 2 * (((1 << (w // 2 + 1)) - 1) & ~s).bit_length())
    print("Minimum width", min(widths))
    assert min(widths) == 36

    def exceptions(c):
        q = 2 if c == 1 else 0
        out = []
        while True:
            if q >= 8:
                u = 36 + psi(q - 8)
                center = (q + c) * 18
                debt = sum(max(0, 18 - 3 * g) for g in range(3, 11))
                if 3 * u >= center + debt:
                    break
                if any(
                    abs(center - (1 << i)) <= u
                    for i in range(2, center.bit_length() + 1)
                ):
                    q += 1
                    continue
            out.append(q - 1 if c == 1 else q + 1)
            q += 1
        return tuple(out)

    E = exceptions(1)
    gaps = exceptions(3)
    print("E", E, "Delta", gaps)
    return E, gaps


def psi(q):
    return 52 * (q // 8) + sum(range(3, 3 + q % 8))


def cliques(S, g, prefix=()):
    yield prefix
    for i, z in enumerate(S):
        yield from cliques(tuple(y for y in S[i + 1 :] if y - z in g), g, prefix + (z,))


@lru_cache(None)
def forced(i, j, l, h):
    first = j - i - 1 + int(i == 0)
    second = h - l - 1
    if max(first, second) < 8:
        return False
    u = 36 + psi(max(first, second) - 8) + psi(min(first, second))
    center = 18 * (first + second + 4 - int(i == 0)) + 19
    p = 1 << (center.bit_length() - 1)
    return min(center - p, 2 * p - center) + 15 <= u


def order_check():
    E, gaps = initial()
    evens = tuple(cliques(E, gaps, (0,)))
    odds = tuple(cliques(gaps, gaps, (0,)))
    assert max(map(len, evens)) == 9 and max(map(len, odds)) == 11
    candidates = survivors = 0
    kinds = set()
    for A in evens:
        for O in odds:
            if len(O) + len(A) != 15:
                continue
            # Translation past all even indices gives the same interval lengths.
            for shift in range(1, max(A) + 2):
                B = tuple(z + shift for z in O)
                if set(A) & set(B):
                    continue
                candidates += 1
                if any(
                    forced(*sorted((*a, *b)))
                    for a in combinations(A, 2)
                    for b in combinations(B, 2)
                ):
                    continue
                if any(forced(*t) for t in combinations(A, 4)) or any(
                    forced(*t) for t in combinations(B, 4)
                ):
                    continue
                survivors += 1
                assert max(A) < min(B)
                assert max(O) in (7, 8) and max(A) <= 6
                if max(O) == 7:
                    assert A == tuple(range(7))
                assert len(A) >= 6
                kinds.add((max(O) - 1, A[1:]))
    print("Rank patterns, survivors and cases", candidates, survivors, len(kinds))
    return sorted(kinds)


def angle_check(q, E):
    z = max(E)
    words = [T for T in combinations(D, z) if extends(T)]
    indices = {i + 1 for i in E if i + 2 in E}
    survived = 0
    for S in combinations(D, q):
        if not ordinary(S, 3) or not joined(S, 4):
            continue
        B = {x for x in D if joined(key(S, (x,)), 4)}
        if len(B) < len(indices):
            continue
        for T in words:
            if len(B.intersection(T)) < len(indices):
                continue
            if not joined(key(S, T), 3):
                continue
            for word in permutations(T):
                if not all(word[i] in B for i in indices):
                    continue
                for j in E[::-1]:
                    if not any(d not in T for d in extends(tuple(sorted(word[:j])))):
                        break
                    if not joined(key(S, word[:j]), 3):
                        break
                    if any(not joined(key(S, word[i + 1 : j]), 4) for i in E if i < j):
                        break
                else:
                    survived += 1
                    assert all(d % 2 for d in (*S, *T))
    print("Odd interval", q, "even indices", E, "all-odd surviving pairs", survived)


def parity_check():
    odd = range(1, 14, 2)
    for f in range(2, 18, 2):
        assert not joined(key(tuple(odd), (f,)), 3)
        for S in combinations(odd, 6):
            assert all(not joined(key(S, W, (f,)), 2) for W in combinations(odd, 3))
            assert all(not joined(key(S, W, (f,)), 3) for W in combinations(odd, 2))
    print("Final fixed even-angle tests passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    for q, E in order_check():
        if q == 7:
            assert any(i + 1 in E and i + 2 in E for i in E)
        angle_check(q, E)
    parity_check()
