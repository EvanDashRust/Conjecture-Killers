"""Finite controls for triple_detour_credit.md, with standard-library Python."""

from collections import Counter
from itertools import combinations, product

from check_equality_linkage import costs, dyadic_free_two_connected, graphs, paths


def angular(y, z, n):
    candidates = [
        (i, j, h)
        for i, j, h in product(range(1, n + 1), range(1, n + 1), (1, 2))
        if h - y <= i - j <= z - h
    ]

    def pair(left, right):
        i, j, h = left
        k, l, g = right
        if i >= k:
            return False
        if h == g == 2 and j == l:
            return True
        if h + g + k - i + abs(l - j) == 4:
            return False
        return h + g + abs(l - j) - (k - i) <= y and (
            j == l or h + g + (k - i) - abs(l - j) <= z
        )

    def extend(cur, remaining):
        best = len(cur)
        for chosen in remaining:
            if any(
                left[1] < middle[1] < chosen[1]
                and left[2] == middle[2] == chosen[2] == 1
                for left, middle in combinations(cur, 2)
            ):
                continue
            best = max(
                best, extend(cur + [chosen], [v for v in remaining if pair(chosen, v)])
            )
        return best

    upper = extend([], candidates)
    if y + z <= 3:
        assert upper <= 1 if not y or y + z < 3 else upper <= 2
    elif y + z == 4:
        assert upper <= 2
    else:
        assert upper <= min(4, y + 2)
    return upper


def check_angular():
    data = {
        (i, j): angular(i, j, 8) for i, j in product(range(6), repeat=2) if i + j <= 5
    }
    cases = Counter()
    for a, b, c, v in product(range(6), range(6), range(6), range(3)):
        if a + b + c + 2 * v > 5:
            continue
        r = data[b, c] + data[a, c]
        upper = r + 1 if not v else 1 + v + 3 * r // 2
        assert upper <= 6
        cases[r, v] += 1
    print(
        "corner bounds (contacts,arc surplus) and counts", dict(sorted(cases.items()))
    )


def chains():
    rows = {
        "B": [(0, 1, [(0, 1)])],
        "T": [(0, 1, [(0, 1), (0, 2), (1, 2)])],
    }
    a = [(v, (v + 1) % 5) for v in range(5)] + [(0, 5), (1, 5)]
    c = a + [(1, 6), (2, 6)]
    rows["A"] = [(2, 4, a)]
    rows["C"] = [(3, 5, c), (5, 3, c)]
    for blocks in ("", "T", "TT", "A", "C"):
        for bridges in product(range(4), repeat=len(blocks) + 1):
            word = "B" * bridges[0] + "".join(
                letter + "B" * k for letter, k in zip(blocks, bridges[1:])
            )
            if not word:
                continue
            for components in product(*(rows[letter] for letter in word)):
                edges = []
                x = 0
                n = 1
                for s, t, local in components:
                    labels = {s: x}
                    for j in range(max(max(e) for e in local) + 1):
                        if j != s:
                            labels[j] = n
                            n += 1
                    x = labels[t]
                    edges.extend((labels[i], labels[j]) for i, j in local)
                g = [set() for _ in range(n + 1)]
                for u, v in edges:
                    g[u].add(v)
                    g[v].add(u)
                for i in range(1, n):
                    if i != x and len(g[i]) == 2:
                        g[n].add(i)
                        g[i].add(n)
                yield word, g, x, n


def check_shared():
    counts = Counter()
    for word, g, x, y in chains():
        if any(
            len(p) in (4, 8, 16)
            for v in range(len(g))
            for w in g[v]
            if v < w
            for p in paths(g, v, w)
        ):
            continue
        X = costs(g, 0, x, {y})
        Y = costs(g, 0, y, {x})
        sx = max(X) - min(X)
        sy = max(Y) - min(Y) if Y else 0
        if sx > 2 or sy > 2:
            continue
        assert min(X) <= 4
        if min(X) >= 3:
            assert sy >= 1
            counts[word] += 1
        if min(X) == 4:
            assert sx == 2
    print("one-sided models of minimum at least three", dict(sorted(counts.items())))


def check_small(n):
    summary = Counter()
    total = 0
    for g in graphs(n, [2] * 3 + [3] * (n - 3), {2}):
        if not dyadic_free_two_connected(g):
            continue
        total += 1
        L = [costs(g, i, j) for i, j in ((0, 1), (0, 2), (1, 2))]
        r = min(L[0])
        gain = sum(max(m) - 2 * min(m) for m in L)
        if gain <= 5:
            assert r <= 6
            summary[r, gain] += 1
    print(
        "order",
        n,
        "tested",
        total,
        "exceptions below 6 by (r,gain)",
        dict(sorted(summary.items())),
    )


def check_prism():
    a = [set() for _ in range(6)]
    for i, j in [(i, (i + 1) % 6) for i in range(6)] + [(0, 2)]:
        a[i].add(j)
        a[j].add(i)
    assert costs(a, 3, 5) == {2, 3, 4}
    assert costs(a, 1, 4) == {3, 4}
    totals = {
        len(p) + len(q) - 2
        for i, j in [(1, 4), (4, 1)]
        for p in paths(a, 3, i)
        for q in paths(a, 5, j)
        if set(p).isdisjoint(q)
    }
    assert totals == {3, 4}
    for l in range(1, 1 << 13):
        survived = not any(l + 5 <= 1 << i <= 2 * l + 7 for i in range(2, 16))
        assert survived == (l + 4 in {1 << i for i in range(2, 16)})
    print("prism linkage totals", sorted(totals), "and 8191 activated lower checks")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    check_angular()
    check_shared()
    for n in range(3, 9):
        check_small(n)
    check_prism()
