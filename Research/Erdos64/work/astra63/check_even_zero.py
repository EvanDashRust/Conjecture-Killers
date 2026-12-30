"""Checks for even_zero.md. Uses Python 3.10+ with assertions enabled."""

from functools import lru_cache
from itertools import combinations


def width(letters):
    S = 1
    for d in letters:
        S |= S << (20 - d)
    w = S.bit_length() - 1
    start = (((1 << (w // 2 + 1)) - 1) & ~S).bit_length()
    return w - 2 * start


def exceptions(c):
    out = []
    for h in range(1, 81):
        q = h + 2 - c
        if q >= 9:
            s = q % 9
            U = 7 * q - 15 - s * (9 - s) // 2
            center = 21 * (h + 2)
            if any(abs(center - (1 << i)) <= U for i in range(2, 15)):
                continue
        out.append(h)
    return tuple(out)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    widths = [width(R) for R in combinations(range(1, 18), 9)]
    print("Nine-subsets", len(widths), "minimum width", min(widths))
    assert len(widths) == 24310 and min(widths) == 48
    E = exceptions(1)
    Delta = exceptions(3)
    print("E through 80", E)
    print("Delta through 80", Delta)

    @lru_cache(None)
    def alpha(S):
        if not S:
            return 0
        return max(
            alpha(S[1:]), 1 + alpha(tuple(x for x in S[1:] if x - S[0] in Delta))
        )

    print("Finite caps", alpha(E), alpha((0, *Delta)))
    assert alpha(E) == 7 and alpha((0, *Delta)) == 10
    print("Three-group caps including zero")
    for name, mr in (("even", 4), ("odd", 6)):
        cap = max(
            l + b + c
            for l in range(1, 6)
            for b in range(6)
            for c in range(1, 6)
            if l + b <= 6 and l + c <= 6 and b + c <= mr
        )
        print(name, cap)
        assert cap == (8 if name == "even" else 9)
