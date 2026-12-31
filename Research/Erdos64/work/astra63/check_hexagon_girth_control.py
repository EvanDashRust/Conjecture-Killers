"""Integer controls for hexagon_girth_control.md. No graph-generation package."""

from collections import Counter
from itertools import product


def verify(t):
    # Columns X, Y, YX, XY, XYX, YXY, ... indexed by final letter.
    def multiply(g, label, inverse):
        if label == 0:
            return g
        last = label - 1
        z = list(g)
        for i in range(t):
            c = 1 if i == 0 else g[2 * i - 2 + (1 - last)]
            z[2 * i + last] = (z[2 * i + last] + (-c if inverse else c)) % 3
        return tuple(z)

    one = (0,) * (2 * t)
    for L in range(1, t + 1):
        for y in (0, 1):
            for signs in product((0, 1), repeat=L):
                g = one
                for j, neg in enumerate(signs):
                    g = multiply(g, 1 + ((y + j) % 2), neg)
                assert g[2 * (L - 1) + (y + L - 1) % 2] == (-1) ** sum(signs) % 3

    root = one, 0
    # Count connected orders only for the smallest examples.
    adj = {}
    pool = [root]

    def children(v):
        g, b = v
        return tuple((multiply(g, i, b), 1 - b) for i in range(3))

    while pool and t <= 6:
        v = pool.pop()
        if v in adj:
            continue
        a, b = v
        N = tuple((multiply(a, i, b), 1 - b) for i in range(3))
        assert len(set(N)) == 3 and v not in N
        adj[v] = N
        for w in N:
            if w not in adj:
                pool.append(w)
    order = 2 * 3 ** (t + (t + 1) // 2)
    if t <= 6:
        assert len(adj) == order
    assert all(adj[w][i] == x for x in adj for i, w in enumerate(adj[x]))
    from functools import lru_cache

    @lru_cache(80000)
    def vertices(v):
        return children(v)

    counts = Counter()
    hits = {}

    def half(P, word):
        v = P[-1]
        if len(P) == 17:
            for R, W in hits.get(v, ()):
                if set(R[1:-1]).isdisjoint(P[1:-1]):
                    return word + W[::-1]
            hits.setdefault(v, []).append((P, word))
            return
        for i, w in enumerate(vertices(v)):
            if w not in P:
                out = half(P + [w], word + str(i))
                if out:
                    return out

    trail = half([root], "")
    if trail:
        sites = [root]
        for c in trail:
            sites.append(vertices(sites[-1])[int(c)])
        assert sites[0] == sites[-1] and len(set(sites)) == 32

    def cycles(P, r):
        v = P[-1]
        for i, w in enumerate(vertices(v)):
            m = r + (i != 0)
            if w == root and len(P) > 2:
                if m <= t:
                    assert len(P) % 4 == 2
                counts[len(P)] += 1
            elif len(P) < 16 and w not in P:
                cycles(P + [w], m)

    cycles([root], 0)
    assert counts[6] == 4
    assert all(L >= 6 for L in counts)
    if t == 10:
        assert trail is None and not counts[16]
        labels = "0102020101202010102020101021202012101021012102010212012010102021"
        sites = [root]
        for c in labels:
            sites.append(vertices(sites[-1])[int(c)])
        assert sites[0] == sites[-1] and len(sites) == 65 and len(set(sites)) == 64
        print("T=10 physical C64 word", labels)
    print(
        "truncation",
        t,
        "vertices",
        order,
        "oriented C4,C6,C8,C16",
        *(counts[j] for j in (4, 6, 8, 16)),
        "C32",
        trail or "absent",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    for t in (4, 5, 6, 7, 8, 9, 10):
        verify(t)
