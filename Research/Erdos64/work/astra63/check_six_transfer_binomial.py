"""Second exact evaluation via ordered output masks and binomial coefficients."""

from functools import cache
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path


@cache
def series(n, word):
    v = n // 2 + 1
    p = {(0,) * v: 1}
    for i in word:
        out = {}
        for j in range(v):
            k = sum((-1) ** l * comb(i, l) * comb(n - i, j - l) for l in range(j + 1))
            if j * 2 == n:
                assert not k % 2
                k //= 2
            for x, t in p.items():
                y = x[:j] + (x[j] + 1,) + x[j + 1 :]
                out[y] = out.get(y, 0) + k * t
        p = out
    return p


def main():
    assert __debug__
    rows = []
    for line in (
        Path(__file__).with_name("six_transfer_weights.txt").read_text().splitlines()
    ):
        *row, t = map(int, line.split())
        a, b = tuple(row[:3]), tuple(row[3:])
        if t > 0:
            ok = (
                (b[0] == 6 and a[0] != 4)
                or (a[0] == 4 and b[2] in range(1, 5) and b[0] + b[2] == 6)
                or (b[0] == 5 and b[2] + b[3] == 1 and a[0] > 0)
            )
            assert ok
        rows.append((a, b, t))
    values = []
    for x, y in product(
        combinations_with_replacement((0, 2, 4), 4),
        combinations_with_replacement((0, 2, 4, 6), 6),
    ):
        if any(x):
            if x.count(4) * 2 + y.count(2) < 3:
                continue
            if y.count(0) + y.count(6) > 3:
                continue
            if x.count(0) == 3 and (not y[0] or y[-1] == 6):
                continue
        elif any(y):
            continue
        p, q = series(5, x), series(6, y)
        v = sum(t * p[a] * q[b] for a, b, t in rows)
        assert v > 0
        values.append(v)
    print(
        "Sorted representatives",
        len(values),
        "minimum",
        min(values),
        "maximum",
        max(values),
    )


if __name__ == "__main__":
    main()
