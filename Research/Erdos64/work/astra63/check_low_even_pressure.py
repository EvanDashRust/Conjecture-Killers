"""Finite support and pressure checks for low_even_pressure.md.
Python 3.10+, assertions enabled.
"""

from functools import lru_cache

cases = [
    (10, 3, 3),
    (12, 5, 4),
    (14, 6, 5),
    (18, 7, 5),
    (20, 7, 4),
    (22, 8, 5),
    (24, 10, 7),
    (26, 11, 8),
    (28, 11, 6),
    (30, 12, 7),
]


def pressure(k, b, r):
    m = k // 2
    D = tuple(range(1, b + 1))
    G = tuple(range(m - b, m))
    cost = m + 1
    exits = 2 * min(b - r + 1, sum(x % 2 for x in G))
    debt = sum(max(0, cost - 3 * g) for g in G[:r])
    assert 3 * sum(G[:r]) > r * cost

    def check(corners):
        states = 0
        allowed = []
        for q in range(2 if corners == 1 else 0, 65):
            h, f = divmod(q, r)
            stable = True

            @lru_cache(None)
            def future(i, needed, f):
                # Least correction 3g-a allowed by the remaining caps.
                temp = []
                for j, g in enumerate(G[i:]):
                    temp.extend([3 * g - cost] * (h + int(j < f)))
                    if len(temp) >= needed:
                        break
                return sum(temp[:needed])

            def miss(i, n, f, bits, odds):
                nonlocal stable, states
                states += 1
                left = q - n
                if left > (b - i) * h + min(f, b - i) or left + odds < h:
                    return False
                w = bits.bit_length() - 1
                if w >= m - 2:
                    start = (((1 << (w // 2 + 1)) - 1) & ~bits).bit_length()
                    radius = w - 2 * start
                    if (
                        radius >= m - 2
                        and 3 * radius + future(i, left, f)
                        >= (n + corners) * cost + debt
                    ):
                        return False
                if left:
                    g = G[i]
                    options = [bits]
                    for _ in range(min(left, h + int(f > 0))):
                        options.append(options[-1] | options[-1] << g)
                    for j in range(len(options) - 1, -1, -1):
                        if miss(
                            i + 1, n + j, f - int(j > h), options[j], odds + j * (g % 2)
                        ):
                            return True
                    return False
                stable = False
                low = (q + corners) * cost - w
                for j in range(low % 2, m, 2):
                    if not any(
                        (bits >> (u // 2)) & 1
                        for p in powers
                        for u in (p - low - j, p - low + j)
                        if u >= 0
                    ):
                        return True
                return False

            powers = [1 << i for i in range(2, ((q + corners) * k).bit_length())]
            if miss(0, 0, f, 1, 0):
                allowed.append(q - 1 if corners == 1 else q + 1)
            if stable:
                return tuple(allowed), q, states
        raise AssertionError("unbounded search")

    E, q1, n1 = check(1)
    delta, q3, n3 = check(3)

    @lru_cache(None)
    def alpha(sequence, cut):
        if not sequence:
            return 0
        y = sequence[0]
        return max(
            alpha(sequence[1:], cut),
            1
            + alpha(tuple(z for z in sequence if z - y >= cut and z - y in delta), cut),
        )

    losses = []
    for cut in range(2, 8):
        e = alpha(tuple(t for t in E if t >= cut), cut)
        o = alpha((0, *delta), cut)
        losses.append(exits - e - o)
    print("k b r", k, b, r, "exits", exits, "stops", q1, q3, "nodes", n1 + n3)
    print("E", E)
    print("Delta", delta)
    print("Savings", *losses)
    assert losses[-1] > 0
    return losses


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    for row in cases:
        pressure(*row)
