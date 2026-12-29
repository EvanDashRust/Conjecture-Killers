"""Small checks of the marker and request channels in graft_control.md.

No modular bulk or donor graph is simulated here.
"""

from itertools import combinations_with_replacement


def dyadic(n):
    return n >= 4 and n & (n - 1) == 0


def prices(h):
    w0 = 1 << (1024 * h - 1).bit_length()
    T = 16 * w0
    W = 1 << (64 * (T + w0)).bit_length()
    q = h.bit_length() + 2
    P = 8 * W << q
    D = 1 << (64 * (4 * P + 2 * (6 * h + 20) * W)).bit_length()
    requests = [[set() for _ in range(1 << h)] for _ in range(h + 1)]
    labels = {}
    for d in range(h + 1):
        for v in range(1 << d):
            bits = [v >> i & 1 for i in reversed(range(d))]
            forbidden = set()
            for a in range(d // 2):
                r = a + 1
                if not any(bits[d - 2 * r + 1 : d - r]) and bits[d - r]:
                    forbidden.add(labels[(d - 2 * r, v >> (2 * r), bits[d - 2 * r])])
            available = [i for i in range(q) if i not in forbidden]
            assert len(available) >= 2
            for turn in range(2 if d < h else 1):
                lab = available[turn]
                labels[d, v, turn] = lab
                z = v if d == h else (v * 2 + turn) << (h - d - 1)
                requests[h - d][z].add((8 * W << lab) - 2 * (h - d))
    requests[h][0].add(P - 2 * (h + 1))
    offsets = [
        0,
        2 * h + 2,
        *range(1, 2 * h + 2, 2),
        *[r * 2 for r in range(1, h + 1) for _ in range(2)],
    ]
    raw = {}
    for x in range(1 << h):
        menu = set().union(*(row[x] for row in requests))
        for i, s in enumerate(offsets, 1):
            if (
                0 < s < 2 * h + 2
                and s % 2 == 0
                and x >> (s // 2 - 1) & 1 != (i - h - 4) % 2
            ):
                continue
            marker = (2 * i + 1) * W
            menu.update((D + marker - s, D - marker - s))
        for r in range(-2 * h - 1, 4 * h + 3, 2):
            menu.add((2 * P if r % 4 == 1 else 4 * P) - r)
        raw[x] = menu
    return raw


def hit(A, B, u):
    return any(dyadic(a + b + u) for a in A for b in B)


def tree(h, allpairs):
    raw = prices(h)
    states = {}
    menus = {}

    def register(j, S):
        key = (j, S)
        if key in menus:
            return
        assert sorted(x % (1 << j) for x in S) == list(range(1 << j))
        A = {v + 2 * j for x in S for v in raw[x]}
        for shift in (-1, 0, 1, 2):
            assert any(dyadic(v + shift) for v in A)
        menus[key] = A
        states.setdefault(j, []).append(key)

    for x in raw:
        register(0, frozenset([x]))
    for j in range(h):
        layer = states[j]
        if allpairs:
            pairs = combinations_with_replacement(layer, 2)
        else:
            pairs = zip(layer[::2], layer[1::2])
        for a, b in pairs:
            x, y = a[1], b[1]
            blocked = hit(menus[a], menus[b], 4)
            if not allpairs:
                assert not blocked
            if blocked:
                continue
            assert len({v >> j & 1 for v in x}) == len({v >> j & 1 for v in y}) == 1
            assert not x & y
            register(j + 1, x | y)
    assert len(states[h]) == 1
    for a, b in combinations_with_replacement(menus, 2):
        A, B = menus[a], menus[b]
        assert hit(A, B, 0) and hit(A, B, 2)
        if a[0] != b[0] or a[0] == h:
            assert hit(A, B, 4)
    print(
        "height",
        h,
        "all grafts" if allpairs else "original",
        "menus by height",
        [len(states[i]) for i in range(h + 1)],
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for h in range(1, 5):
        tree(h, h < 4)
