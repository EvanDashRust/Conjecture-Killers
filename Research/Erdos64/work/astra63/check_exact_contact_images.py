"""Direct folded-window and image arithmetic controls."""

from collections import Counter
from itertools import combinations, product


def power(k):
    return k >= 1 and k & (k - 1) == 0


def images():
    separate = same = 0
    for d in range(2, 66):
        s = 1 << (3 * d).bit_length()
        assert 3 * d < s <= 6 * d
        powers = [i for i in range(1, d + 1) if power(i)]
        for p, q in product(powers, repeat=2):
            a = {p, s - p}
            assert len(a) == 2
            # Larger distances than s+d have disjoint images.
            for j in range(1, s + d + 2):
                b = {j + q, j + s - q}
                if a & b:
                    assert j + p + q >= 4 and power(j + p + q)
                if j <= d:
                    assert len(a | b) >= 3
                    same += 1
                separate += 1
    print("two-resource pairs", separate, "one-resource pairs", same)


def edges(g, u, v):
    g[u].add(v)
    g[v].add(u)


def costs(g, u, v, allowed):
    todo = [(u, {u})]
    out = set()
    while todo:
        x, seen = todo.pop()
        for y in g[x] - seen:
            if y == v:
                out.add(len(seen))
            elif y in allowed:
                todo.append((y, seen | {y}))
    return out


def no_dyadics(g):
    for i in range(len(g)):
        for j in g[i]:
            if i < j and any(
                k >= 3 and power(k + 1) for k in costs(g, i, j, set(range(len(g))))
            ):
                return False
    return True


def test(n):
    x, z, y = n, n + 1, n + 2
    inner = set(range(n))
    pairs = list(combinations(inner, 2))
    groups = Counter()
    for mask in range(1 << len(pairs)):
        base = [set() for _ in range(n + 3)]
        for j, (u, v) in enumerate(pairs):
            if mask >> j & 1:
                edges(base, u, v)
        if any(not costs(base, 0, i, inner) for i in range(1, n)):
            continue
        tips = [i for i in range(n) if len(base[i]) >= 1]
        for u, v in product(tips, repeat=2):
            if u == v:
                continue
            g = [a.copy() for a in base]
            edges(g, u, x)
            edges(g, v, z)
            if any(len(g[i]) < 2 for i in inner):
                continue
            paths = costs(g, x, z, inner)
            if len(paths) != 1:
                continue
            d = next(iter(paths))
            choices = sorted(i for i in inner if len(g[i]) >= 3)
            forced = inner - set(choices)
            for subset in range(1 << len(choices)):
                c = forced | {i for j, i in enumerate(choices) if subset >> j & 1}
                if not c:
                    continue
                h = [a.copy() for a in g]
                for i in c:
                    edges(h, y, i)
                j = x
                for _ in range(d - 1):
                    h.append(set())
                    edges(h, j, len(h) - 1)
                    j = len(h) - 1
                edges(h, j, z)
                if not no_dyadics(h):
                    continue
                assert len(c) >= 2
                for i in x, z:
                    assert any(power(k) for k in costs(h, i, y, inner))
                groups[d] += 1
    print("labelled exact leaf-end models, interior size", n, "by span", dict(groups))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    images()
    for size in range(2, 6):
        test(size)
