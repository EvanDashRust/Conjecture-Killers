"""Exhaustive arithmetic checks for even_thirty_eight.md. Python 3.10+, assertions on."""

from collections import Counter
from itertools import combinations

D = tuple(range(1, 17))
all_angles = tuple(range(1, 20))


def angle(x):
    return min(x % 38, (-x) % 38)


def add(mask, d):
    assert 1 <= d <= 19
    return (mask << (1 + d)) | (mask << (39 - d))


def vals(ds):
    mask = 1
    for d in ds:
        mask = add(mask, d)
    return mask


def safe(mask):
    """An even price set missing all dyadics."""
    if ((mask & -mask).bit_length() - 1) % 2:
        return False
    assert mask.bit_length() < 2048
    return not any((mask >> p) & 1 for p in (4, 8, 16, 32, 64, 128, 256, 512, 1024))


def ordinary(mask, corners):
    middle = mask << (20 * corners)
    return any(safe((middle << j) | (middle >> j)) for j in range(19))


def joined(mask, corners):
    """Two disjoint path sections connected by two terminal arcs."""
    middle = mask << (20 * corners)
    if any(safe(middle << t) for t in range(4, 39)):
        return True
    return corners > 0 and safe(middle << 3) and safe(middle << 39)


def initial():
    minimum = 10000
    for labels in combinations(D, 9):
        lo = sum(labels) + 9
        gains = sum(19 - d for d in labels)
        mask = vals(labels)
        start = 1 + max(
            (x for x in range(gains // 2 + 1) if not (mask >> (lo + 2 * x)) & 1),
            default=-1,
        )
        minimum = min(minimum, gains - 2 * start)
        assert not ordinary(mask, 1)
    assert minimum == 51
    print("Nine-turn minimum width", minimum)

    def exceptions(c):
        q = 2 if c == 1 else 0
        ans = []
        while True:
            if q == 9 and c == 1:
                q += 1
                continue
            if q >= 9:
                h, s = divmod(q - 9, 9)
                u = 51 + 63 * h + sum(range(3, 3 + s))
                center = 20 * (q + c)
                if 3 * u >= center + sum(max(0, 20 - 3 * g) for g in range(3, 12)):
                    break
                if any(
                    abs(center - (1 << i)) <= u
                    for i in range(2, center.bit_length() + 1)
                ):
                    q += 1
                    continue
            ans.append(q - 1 if c == 1 else q + 1)
            q += 1
        return tuple(ans)

    E = exceptions(1)
    gaps = exceptions(3)
    print("E", E, "Delta", gaps)

    def sets(X, r):
        return [
            s
            for s in combinations(X, r)
            if all(b - a in gaps for a, b in combinations(s, 2))
        ]

    assert not sets(E, 8) and not sets(gaps, 10)
    assert all(max(s) <= 7 for s in sets(E, 6))
    assert all(max(s) <= 9 for s in sets(gaps, 8))


def endpoint_options(s):
    for a in all_angles:
        for b in range(a, 20):
            core = add(add(s, a), b)
            if not ordinary(core, 1):
                continue
            A = [f for f in all_angles if joined(add(core, f), 1)]
            R = [
                x
                for x in D
                if joined(add(core, x), 2)
                and any(angle(f + x) in A or angle(f - x) in A for f in A)
            ]
            yield core, A, R


def can_assign(core, A, R, stats):
    def extend(word):
        stats["prefixes"] += 1
        h = len(word)
        if h == 7:
            stats["words"] += 1
            records = []
            for index in range(1, 8):
                part = word[:index]
                row = []
                for f in all_angles:
                    if index > 1 and f not in A:
                        continue
                    if not joined(more(core, (*part, f)), 0):
                        continue
                    if not any(safe(vals((*part, f, d))) for d in D if d not in word):
                        continue
                    if index == 7:
                        row.append((f, None))
                    else:
                        for sign in (-1, 1):
                            back = angle(f + sign * word[index])
                            if back in A:
                                row.append((f, back))
                if not row:
                    return False
                records.append(row)

            def place(pairs):
                j = len(pairs) + 1
                if j == 8:
                    return True
                for f, back in records[j - 1]:
                    for i in range(1, j):
                        if not joined(
                            more(core, (*word[i + 1 : j], pairs[i - 1][1], f)), 0
                        ):
                            break
                    else:
                        if place((*pairs, (f, back))):
                            return True
                return False

            return place(())
        for x in R if h >= 2 else D:
            if x in word:
                continue
            next_word = (*word, x)
            if not joined(more(core, next_word), 1):
                continue
            if any(
                not joined(more(core, next_word[i + 1 :]), 2)
                for i in range(1, len(next_word))
            ):
                continue
            if not any(
                ordinary(vals((*next_word, d)), 1) for d in D if d not in next_word
            ):
                continue
            if extend(next_word):
                return True
        return False

    return extend(())


def more(mask, ds):
    for d in ds:
        mask = add(mask, d)
    return mask


def audit(q):
    stats = Counter()
    for letters in combinations(D, q):
        stats["sets"] += 1
        s = vals(letters)
        if not ordinary(s, 3) or not joined(s, 4):
            continue
        stats["retained"] += 1
        needed = 3 if q == 8 else 5
        if sum(joined(add(s, d), 4) for d in D) < needed:
            continue
        stats["gap_two"] += 1
        for core, A, R in endpoint_options(s):
            if len(R) < (2 if q == 8 else 5):
                continue
            stats["endpoint_pairs"] += 1
            assert q == 7 and not can_assign(core, A, R, stats), letters
    print(q, dict(stats))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    initial()
    audit(8)
    audit(7)
