"""Exact entire integer separation for six-target transfers. No optimizer needed."""

from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path


def hist(k, n):
    if k == 1:
        return [(n,)]
    return [(i,) + a for i in range(n + 1) for a in hist(k - 1, n - i)]


@cache
def local(n, weight):
    # A character on even words is a subset up to complement.
    # At a tied size, require the first bit to be zero.
    result = [0] * (1 + n // 2)
    base = (1 << weight) - 1
    for mask in range(1 << n):
        width = mask.bit_count()
        if 2 * width > n or (2 * width == n and mask & 1):
            continue
        result[width] += (-1) ** ((base & mask).bit_count())
    return tuple(result)


@cache
def sums(n, word_hist):
    size = len(word_hist)
    values = {(0,) * size: 1}
    for i, count in enumerate(word_hist):
        for _ in range(count):
            result = Counter()
            for t, scale in enumerate(local(n, 2 * i)):
                for key, before in values.items():
                    new = list(key)
                    new[t] += 1
                    result[tuple(new)] += scale * before
            values = dict(result)
    return values


def possible(x, y):
    # Word sizes 0,2,4 and 0,2,4,6.
    if x[0] == 4:
        return y[0] == 6
    if 2 * x[2] + y[1] < 3:
        return False
    if y[0] + y[3] >= 4:
        return False
    return x[0] != 3 or y[0] + y[3] == 0


def forbidden(q, r):
    # Smaller character sizes 0,1,2 and 0,1,2,3.
    if r[0] == 6:
        return q[0] != 4
    if q[0] == 4 and r[0] >= 2 and r[1] + r[3] == 0:
        return True
    return bool(r[0] == 5 and r[1] == 0 and q[0])


def main():
    assert __debug__, "Use Python without -O"
    coeff = {}
    path = Path(__file__).with_name("six_transfer_weights.txt")
    for line in path.read_text().splitlines():
        fields = tuple(map(int, line.split()))
        assert len(fields) == 8
        k = fields[:3], fields[3:7]
        assert all(t >= 0 for t in fields[:-1])
        assert sum(k[0]) == 4 and sum(k[1]) == 6
        assert k not in coeff
        assert fields[-1] < 0 or forbidden(*k)
        coeff[k] = fields[-1]
    words = list(product(hist(3, 4), hist(4, 6)))
    masses = []
    for x, y in words:
        if possible(x, y):
            u, v = sums(5, x), sums(6, y)
            t = sum(w * u.get(q, 0) * v.get(r, 0) for (q, r), w in coeff.items())
            assert t > 0, (x, y, t)
            masses.append(t)
    print("One-coordinate tables")
    for n in (5, 6):
        print(n, [local(n, w) for w in range(0, n + 1, 2)])
    print("Word types", len(words), "allowed", len(masses))
    print(
        "Nonzero coefficients",
        len(coeff),
        "positive",
        sum(x > 0 for x in coeff.values()),
    )
    print("Coefficient sums on allowed words", min(masses), max(masses))


if __name__ == "__main__":
    main()
