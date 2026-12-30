"""Checks for even_thirty_six.md. Python 3.10+ with assertions enabled."""

from functools import lru_cache
from itertools import combinations, permutations

D = tuple(range(1, 16))


def vals(ds):
    mask = 1
    for d in ds:
        mask = (mask << (d + 1)) | (mask << (37 - d))
    return mask


def safe(mask):
    assert mask.bit_length() < 2048
    return not ((mask & -mask).bit_length() - 1) % 2 and not any(
        (mask >> p) & 1 for p in (4, 8, 16, 32, 64, 128, 256, 512, 1024)
    )


@lru_cache(None)
def ordinary(ds, c):
    middle = vals(ds) << (19 * c)
    return any(safe((middle << j) | (middle >> j)) for j in range(18))


@lru_cache(300000)
def joined(ds, c):
    middle = vals(ds) << (19 * c)
    if any(safe(middle << t) for t in range(4, 37)):
        return True
    return safe(middle << 3) and safe(middle << 37)


def initial():
    minimum = 999
    for letters in combinations(D, 8):
        s = 1
        for d in letters:
            s |= s << (18 - d)
        w = s.bit_length() - 1
        start = (((1 << (w // 2 + 1)) - 1) & ~s).bit_length()
        minimum = min(minimum, w - 2 * start)
    assert minimum == 28
    print("Eight-turn minimum width", minimum)

    def exceptions(c):
        q = 2 if c == 1 else 0
        out = []
        while True:
            if q >= 8:
                h, s = divmod(q - 8, 8)
                u = 28 + 52 * h + sum(range(3, 3 + s))
                center = 19 * (q + c)
                if 3 * u >= center + sum(max(0, 19 - 3 * g) for g in range(3, 11)):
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

    def sets(X, r):
        return [
            s
            for s in combinations(X, r)
            if all(b - a in gaps for a, b in combinations(s, 2))
        ]

    assert not sets(E, 10) and not sets(gaps, 10)
    assert all(max(s) <= 9 for s in sets(E, 6))
    assert all(max(s) <= 9 for s in sets(gaps, 7))


def possible(S, h):
    A = set(D) - set(S)
    if h < 7:
        return any(
            ordinary(tuple(sorted((*T, d))), 1) for T in combinations(S, h) for d in A
        )
    if h == 7:
        return any(ordinary(tuple(sorted((*S, d))), 1) for d in A)
    if h == 8:
        return any(ordinary(tuple(sorted((*S, d, e))), 1) for d in A for e in A)
    assert h == 9
    return any(
        ordinary(tuple(sorted((*S, d, e, f))), 1)
        for d in A
        for e in A
        for f in D
        if f != e
    )


def prefixes():
    count = 0
    out = set()
    for S in combinations(D, 7):
        active = [h for h in range(5, 10) if possible(S, h)]
        if len(active) < 3:
            continue
        assert active in ([5, 6, 7], [5, 6, 8])
        count += 1
        A = set(D) - set(S)
        for W in permutations(S):
            if all(
                any(ordinary(tuple(sorted((*W[:j], d))), 1) for d in A)
                for j in range(1, 7)
            ):
                out.add(W[:6])
    print("Eligible seven-sets and six-turn prefixes", count, len(out))
    return out


def check(words):
    for S in combinations(D, 8):
        assert not joined(S, 4)
    retained = tested = 0
    for S in combinations(D, 7):
        if not ordinary(S, 3) or not joined(S, 4):
            continue
        B = {d for d in D if joined(tuple(sorted((*S, d))), 4)}
        if len(B) < 4:
            continue
        retained += 1
        for W in words:
            if not B.issuperset(W[2:6]):
                continue
            tested += 1
            for h in range(1, 7):
                if not joined(tuple(sorted((*S, *W[:h]))), 3):
                    break
                if any(
                    not joined(tuple(sorted((*S, *W[i + 1 : h]))), 4)
                    for i in range(1, h)
                ):
                    break
            else:
                raise AssertionError((S, W))
    print("Odd interval sets and tested pairs", retained, tested)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    initial()
    check(prefixes())
