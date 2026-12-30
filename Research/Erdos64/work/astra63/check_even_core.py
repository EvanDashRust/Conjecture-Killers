"""Independent checks for even_core.md. Python 3.10+ with assertions."""

from collections import Counter, deque
from functools import lru_cache
from itertools import combinations


def feasible(k, r, letters, U):
    m = k // 2
    a = m + 1
    bits = 1
    for d in letters:
        bits |= bits << (m - d)
    w = bits.bit_length() - 1
    start = (((1 << (w // 2 + 1)) - 1) & ~bits).bit_length()
    if w - 2 * start < U:
        return False
    for corners in (1, 3):
        center = (r + corners) * a
        # Test signed pivot sum +j or -j. Only tests of even prices matter.
        low = center - w
        for j in range(low % 2, m, 2):
            ok = False
            for power in (4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048):
                if power > center + w + j:
                    break
                x = power - low
                if (x >= j and bits >> ((x - j) // 2) & 1) or (
                    x + j >= 0 and bits >> ((x + j) // 2) & 1
                ):
                    ok = True
                    break
            if not ok:
                return False
    return True


def faces(mask):
    x = mask
    while x:
        bit = x & -x
        yield mask ^ bit
        x -= bit


def core(k, b, r, t, U):
    fam = set()
    deg = Counter()
    for letter in combinations(range(1, b + 1), r):
        if feasible(k, r, letter, U):
            mask = sum(1 << (d - 1) for d in letter)
            fam.add(mask)
            deg.update(faces(mask))
    before = len(fam)
    todo = deque(x for x, v in deg.items() if v < t)
    while todo:
        x = todo.popleft()
        if deg[x] == 0:
            continue
        for i in range(b):
            mask = x | 1 << i
            if mask not in fam:
                continue
            fam.remove(mask)
            for y in faces(mask):
                deg[y] -= 1
                if deg[y] == t - 1:
                    todo.append(y)
    assert fam
    actual = Counter(y for edge in fam for y in faces(edge))
    assert min(actual.values()) >= t
    return before, len(fam), len(actual), min(actual.values())


def pressure(k, b, r, t, U):
    m = k // 2
    a = m + 1
    assert U >= m - 2 and b < m and 2 <= r <= b
    assert (r + 3) * k <= 2048
    gains = tuple(range(m - b, m - b + r))
    total = sum(gains)
    loss = sum(max(0, a - 3 * g) for g in gains)
    assert 3 * total > r * a

    def exceptions(c):
        q = 2 if c == 1 else 0
        out = []
        while True:
            if q == r:
                q += 1
                continue
            if q > r:
                h, s = divmod(q - r, r)
                width = U + h * total + sum(gains[:s])
                center = a * (q + c)
                if 3 * width >= center + loss:
                    break
                below = 1 << (center.bit_length() - 1)
                if min(center - below, 2 * below - center) <= width:
                    q += 1
                    continue
            out.append(q - 1 if c == 1 else q + 1)
            q += 1
        return tuple(out)

    E = exceptions(1)
    gaps = exceptions(3)

    @lru_cache(None)
    def alpha(S):
        if not S:
            return 0
        return max(alpha(S[1:]), 1 + alpha(tuple(v for v in S[1:] if v - S[0] in gaps)))

    even = alpha(E)
    odd = alpha((0, *gaps))
    assert even + odd < 2 * t
    return E, gaps, even, odd


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    for row in ((50, 20, 10, 10, 71), (52, 20, 9, 9, 55)):
        E, gaps, even, odd = pressure(*row)
        print("Input", row)
        print("E", E)
        print("Delta", gaps)
        print("Blocker caps", even, odd)
        print("Initial sets, final sets, shadows, minimum codegree", *core(*row))
