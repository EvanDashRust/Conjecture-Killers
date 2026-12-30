"""Exact checks companion to even_center.md. Python 3.10+.
Run from this directory, assertions enabled.
  cc -std=c11 -O3 -UNDEBUG even_center.c -o even_center
  python -B check_even_center.py --exe ./even_center
Use --table other.txt to check another distance table.
"""

from pathlib import Path
from argparse import ArgumentParser
from functools import lru_cache
from subprocess import run


def test(k, r, b, U, D):
    assert k % 2 == 0 and k >= 6
    m = k // 2
    assert b == len(D) == len(set(D)) and 2 <= r <= b
    assert min(D) > 0 and max(D) < m and U >= m - 2
    gains = sorted(m - d for d in D)
    t = min(b - r + 1, sum(x % 2 for x in gains))
    assert t > 0
    block = sum(gains[:r])
    assert 3 * block > r * (m + 1)
    debt = sum(max(0, m + 1 - 3 * x) for x in gains[:r])

    def exceptions(c):
        # Number of assigned turns. Additional c corners have arbitrary distances.
        q = 2 if c == 1 else 0
        ans = []
        while True:
            if q >= r:
                h, f = divmod(q - r, r)
                width = U + h * block + sum(gains[:f])
                center = (q + c) * (m + 1)
                if 3 * width >= center + debt:
                    break
                a = 1 << (center.bit_length() - 1)
                if min(center - a, 2 * a - center) <= width:
                    q += 1
                    continue
            ans.append(q - 1 if c == 1 else q + 1)
            q += 1
        return tuple(ans)

    E = exceptions(1)
    G = exceptions(3)
    gaps = set(G)

    @lru_cache(None)
    def alpha(sites):
        if not sites:
            return 0
        old = sites[0]
        a = 1 + alpha(tuple(x for x in sites[1:] if x - old in gaps))
        if a == len(sites):
            return a
        return max(a, alpha(sites[1:]))

    even = alpha(E)
    odd = alpha((0, *G))
    assert even + odd < 2 * t, (k, E, G, even, odd, t)
    return even, odd, 2 * t


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    parser = ArgumentParser()
    parser.add_argument(
        "--table",
        type=Path,
        default=Path(__file__).with_name("even_center_distances.txt"),
    )
    parser.add_argument("--exe", type=Path)
    args = parser.parse_args()
    text = args.table.read_text(encoding="utf-8")
    rows = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        k, r, b, U, *D = map(int, line.split())
        assert k not in rows
        rows[k] = [r, b, U, *test(k, r, b, U, D)]
    assert rows
    if args.exe:
        proc = run(
            [str(args.exe.resolve())],
            input=text,
            capture_output=True,
            text=True,
            check=True,
        )
        lines = proc.stdout.splitlines()
        assert len(lines) == len(rows)
        for k, line in zip(rows, lines):
            kk, u, nodes = map(int, line.split())
            assert kk == k and u == rows[k][2] and nodes > 0
            rows[k].append(nodes)
        print("k r b U even odd exits nodes")
    else:
        print("k r b U even odd exits (width hypothesis external)")
    for k in sorted(rows):
        print(k, *rows[k])
    print("Rows", len(rows))
