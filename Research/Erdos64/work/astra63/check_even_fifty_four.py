"""Independent checks for even_fifty_four.md. Python 3.10+, assertions enabled."""

from functools import lru_cache
from itertools import combinations


def widths():
    for q, required in [(10, 52), (11, 94)]:
        best = special = 9999
        rows = 0
        for gains in combinations(range(5, 27), q):
            evens = sum(g % 2 == 0 for g in gains)
            if evens == q:
                continue
            rows += 1
            s = 1
            for g in gains:
                s |= s << g
            w = s.bit_length() - 1
            a = (((1 << (w // 2 + 1)) - 1) & ~s).bit_length()
            u = w - 2 * a
            best = min(best, u)
            if evens >= 9:
                special = min(special, u)
        assert best >= required, (q, best)
        print("q", q, "family", rows, "minimum", best)
        if q == 11:
            assert special >= 113
            print("q 11 at least nine even gains, minimum", special)


def exceptions(c, U):
    gains = list(range(5, 16))
    assert sum(gains) == 110
    debt = sum(max(0, 28 - 3 * g) for g in gains)
    out = []
    q = 2 if c == 1 else 0
    while True:
        if q >= 11:
            h, s = divmod(q - 11, 11)
            width = U + h * 110 + sum(gains[:s])
            center = 28 * (q + c)
            if 3 * width >= center + debt:
                break
            if any(
                abs(center - (1 << i)) <= width
                for i in range(2, center.bit_length() + 1)
            ):
                q += 1
                continue
        out.append(q - 1 if c == 1 else q + 1)
        q += 1
    return tuple(out)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    widths()
    delta = exceptions(3, 94)
    E = exceptions(1, 94)
    short = exceptions(1, 113)

    @lru_cache(None)
    def alpha(sites):
        if not sites:
            return 0
        return max(
            alpha(sites[1:]),
            1 + alpha(tuple(y for y in sites[1:] if y - sites[0] in delta)),
        )

    print("Delta", delta)
    print("E", E)
    print("Short E", short)
    odd = alpha((0, *delta))
    assert odd == 13
    for count, indices, exits in [(8, E, 24), (9, short, 24), (10, short, 22)]:
        if count != 9:
            indices = tuple(i for i in indices if i != 9)
        even = alpha(indices)
        print("Previous evens", count, "even and odd caps", even, odd, "exits", exits)
        assert even + odd < exits
