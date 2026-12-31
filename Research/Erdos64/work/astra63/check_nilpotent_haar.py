"""Finite coordinate controls for nilpotent_haar.md. Standard Python 3.10+."""

from collections import defaultdict


def trace(p, start, letters):
    x, y, b = start
    out = [start]
    for letter in letters:
        step = (-1) ** b
        x = (x + (letter == "1") * step) % p
        y = (y + (letter == "2") * step) % p
        b ^= 1
        out.append((x, y, b))
    return out


def hexagon(p, start, letters):
    w = trace(p, start, letters)
    assert w[0] == w[-1] and len(set(w)) == len(letters) == 6
    return set(w)


def connect(p, start, letters, v, bridge):
    first = hexagon(p, (0, 0, 0), "012012")
    second = hexagon(p, (*start, 0), letters)
    assert not first & second
    w = trace(p, v, bridge)
    assert (
        len(w) == 3 and w[0] in first and w[1] not in first | second and w[-1] in second
    )


def rotate(v):
    x, y = v
    return -y, x - y


def test_word():
    translations = [(1, 0), (0, 1), (-1, -1)]
    u = v = t = 0
    seen = defaultdict(list)
    word = "0120121201012101"
    for i, label in enumerate(word):
        b = i % 2
        seen[((u + v + t) % 3, (u + v) % 3, b)].append((i, u, v, t))
        if label == "1":
            t = (t + (-1) ** b) % 3
        if label == "2":
            x, y = translations[(t + b) % 3]
            u += (-1) ** b * x
            v += (-1) ** b * y
            t = (t - (-1) ** b) % 3
    assert (u, v, t) == (0, 0, 0)
    pairs = []
    for matches in seen.values():
        if len(matches) == 1:
            continue
        (i, x, y, b), (j, a, c, d) = matches
        assert b == d
        z = rotate(rotate((-1, 1)))
        assert (a - x, c - y) in (z, tuple(-e for e in z))
        pairs.append((i, j))
    assert sorted(pairs) == [(0, 6), (7, 15)]
    print("Quotient repeats in sixteen-step word", sorted(pairs))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    connect(3, (0, 2), "010101", (2, 1, 1), "12")
    connect(3, (0, 1), "121212", (2, 1, 1), "10")
    for q in range(5, 101):
        connect(q, (2, 0), "012012", (0, 0, 0), "10")
    print("Disjoint hexagons with two-step connectors", 98)
    test_word()
