"""Replay the grouped-ports proof for arbitrary direct and suspended links.

Use normal Python (no -O). Standard library only. A row includes one
unit for an external link. Add T for each external suspension.
"""

from collections import Counter, defaultdict
from itertools import combinations, pairwise, permutations, product


def power(n):
    return n >= 4 and n & (n - 1) == 0


def hit(s):
    return any(power(v) for v in s)


def add(*rows):
    s = {0}
    for row in rows:
        s = {u + v for u in s for v in row}
    return tuple(sorted(s))


A = (2, 5)
D = (3, 4)
T = (2, 3)
F = (3, 4, 6, 7, 8)
G = (2, 5, 6, 7)


def sig(v):
    return v[-1] - 2 * v[0]


def strong(v):
    return v == F or sig(v) >= 3


def ordinary(h, x, q):
    return add(*([A] * (h - q) + [D] * q + [T] * x))


def base_checks():
    for h in range(2, 20):
        for x in range(h + 1):
            for q in range(min(3, h) + 1):
                row = ordinary(h, x, q)
                low = 2 * h + 2 * x + q
                high = 5 * h + 3 * x - q
                assert (row[0], row[-1]) == (low, high)
                if x + q >= 2:
                    assert len(row) == high - low + 1
                if not hit(row):
                    if 0 < x < h:
                        assert q not in (1, 2)
                        if q == 0:
                            assert x == 1
                        if x == 1 and q == 3:
                            assert h in (3, 6)
                    if x == h:
                        assert q and (h & (h - 1)) == 0
                    if x == 0:
                        assert h not in (2, 4)
                        assert q != 2 and (q != 3 or h == 3)
                        assert q != 1 or h not in (3, 4, 6, 7)
                    if h == 3:
                        assert x <= 1 and (x == 0 or q == 3)
    for h in range(7, 17):
        assert hit(ordinary(h, 0, 1)) or hit(ordinary(h - 4, 1, 0))
    for u, v in product((F, G), (A, D)):
        assert hit(add(u, v, T, T))
    assert hit(add(G, G, T))
    print("Ordinary checks through 19 and local loop sums passed")


def near(x, y):
    return x // 5 == y // 5 and abs(x - y) in (1, 4)


def body(n, edges):
    # Edges have third entry 0 for direct or 1 for suspended.
    graph = defaultdict(dict)
    for a, b, k in edges:
        assert a not in graph and b not in graph
        graph[a][b] = graph[b][a] = (3, 4) if k else (1,)
    for i in range(n):
        for v in range(5):
            a = 5 * i + v
            b = 5 * i + (v + 1) % 5
            assert b not in graph[a]
            graph[a][b] = graph[b][a] = (1,)
    free = {v for v in graph if len(graph[v]) == 2}
    rows = defaultdict(set)

    class Dyadic(Exception):
        pass

    def dfs(x, sums, path):
        for y, lengths in graph[x].items():
            new = {v + a for v in sums for a in lengths}
            if y == path[0]:
                if len(path) >= 3 and hit(new):
                    raise Dyadic
            elif y not in path:
                if path[0] in free and y in free and path[0] < y:
                    rows[path[0], y].update(v + 1 for v in new)
                dfs(y, new, path + [y])

    try:
        for x in graph:
            dfs(x, {0}, [x])
    except Dyadic:
        return None
    assert set(rows) == set(combinations(sorted(free), 2))
    return {p: tuple(sorted(v)) for p, v in rows.items()}


def patterns():
    yield "L", 1, [(0, 2, 1)]
    # A bundle containing a direct link, plus an optional loop.
    ds = [(0, 5, 0), (1, 6, 1)]
    yield "B", 2, ds
    yield "B", 2, ds + [(4, 9, 1)]
    yield "B", 2, ds + [(2, 4, 1)]
    # A bundle of two or three suspensions. Normalize its first
    # link to 0,5 and its second by independent reflections.
    for k in (2, 3):
        for left in combinations(range(1, 5), k - 1):
            if left[0] > 2:
                continue
            for right in permutations(range(6, 10), k - 1):
                if right[0] > 7:
                    continue
                edges = [(0, 5, 1)] + [(u, v, 1) for u, v in zip(left, right)]
                if any(
                    near(x, w) and near(z, t)
                    for (x, z, _), (w, t, _) in combinations(edges, 2)
                ):
                    continue
                yield "C", 2, edges
    # Put the center first, then the leaf on a double bundle,
    # then the other leaf. Normalize each leaf independently.
    for k in (2, 3):
        for right_tail in permutations(range(11, 15), k - 1):
            if right_tail[0] > 12:
                continue
            right = (10,) + right_tail
            for left in ((5, 6), (5, 7)):
                for second in range(1, 5):
                    a = (0, second)
                    if near(*a) and near(*left):
                        continue
                    for c in combinations(sorted(set(range(1, 5)) - set(a)), k):
                        edges = [
                            (x, y, 1)
                            for x, y in list(zip(a, left)) + list(zip(c, right))
                        ]
                        if any(
                            near(x, w) and near(z, t)
                            for (x, z, _), (w, t, _) in combinations(edges, 2)
                        ):
                            continue
                        yield "E", 3, edges


def enumerate_rows():
    counts = Counter()
    reject = Counter()
    geometry = defaultdict(set)
    choices = Counter()
    for name, n, edges in patterns():
        g = body(n, edges)
        if g is None:
            reject[name] += 1
            continue
        counts[name] += 1
        if name == "L":
            assert g == {(1, 3): F, (1, 4): F, (3, 4): G}
        for x in {z for f in g for z in f}:
            number = sum(strong(v) for f, v in g.items() if x in f)
            assert number >= 2
            choices[name, number] += 1
        for (x, y), v in g.items():
            same = x // 5 == y // 5
            geometry[v].add((name, same))
            if same or (name == "E" and x < 5):
                assert strong(v)
            assert sig(v) >= -2 and max(u - t for t, u in pairwise(v)) <= 7
            if sig(v) == 3:
                assert v[0] % 2 == 0
            if v == F:
                assert name == "L"
            if strong(v):
                continue
            if name == "C":
                assert any(set(z) <= set(v) for z in (add(A, A, T), add(A, D, T)))
            elif name == "E":
                assert set(add(A, A, D, T, T)) <= set(v)
            else:
                assert name == "B"
    print("Surviving normalized patterns", sorted(counts.items()))
    print("Rejected by an internal dyadic", sorted(reject.items()))
    print("Entrance counts by number of strong exits", sorted(choices.items()))
    return geometry


def local(geometry):
    strong_rows = {v for v in geometry if strong(v)}
    weak_rows = set(geometry) - strong_rows
    all_rows = set(geometry) | {A, D}
    print("Distinct grouped rows by strength", len(strong_rows), len(weak_rows))
    print("Weak rows")
    for row in sorted(weak_rows):
        print(sorted(geometry[row]), row)
    misses = Counter()
    for u in strong_rows:
        for v in all_rows:
            for x in range(3):
                if not hit(add(u, v, *([T] * x))):
                    assert all(same for _, same in geometry[u])
                    if v not in (A, D):
                        assert geometry[v] == {("B", False)} and v == tuple(
                            range(6, 12)
                        )
                        assert x == 0 and geometry[u] == {("C", True)}
                    misses[
                        "digon vs ordinary" if v in (A, D) else "digon vs grouped"
                    ] += 1
        for x in range(3):
            if not hit(add(D, D, u, *([T] * x))):
                assert geometry[u] == {("C", True)} and x <= 1
                misses["three sites"] += 1
        for v in strong_rows | {A}:
            for x in range(4):
                if not hit(add(D, D, u, v, *([T] * x))):
                    assert x == 3 and (u, v) == (F, A)
                    misses["four sites"] += 1
    print("Short missed cases by row choices", sorted(misses.items()))


def safe(row):
    # A six-wide interval survives gaps up to seven.
    prev = start = -10
    for i in row:
        if i != prev + 1:
            start = i
        if i - start >= 6 and i >= 2 * start - 2:
            return True
        prev = i
    return False


def minimal(rows):
    return {x for x in rows if not any(set(y) < set(x) for y in rows)}


def verify(name, prefix, repeat, first, cap=None):
    # Prefix and repeat choices consist of (base rows, allow suspension).
    states = {(0, (0,))}
    sizes = []
    for n in range(1, 30):
        rows, suspended = prefix[n - 1] if n <= len(prefix) else repeat
        nxt = set()
        for x, base in states:
            for v in rows:
                for bit in range(int(suspended) + 1):
                    used = x + bit if cap is not None else 0
                    if cap is not None and used > cap:
                        continue
                    row = add(base, v, T if bit else (0,))
                    if n < len(prefix) or not safe(row):
                        nxt.add((used, row))
        if n >= first:
            assert all(hit(row) for _, row in nxt)
        sizes.append(len(nxt))
        states = nxt
        if not states:
            break
    assert not states
    print(name, sizes)


def main():
    assert __debug__
    base_checks()
    geometry = enumerate_rows()
    local(geometry)
    strong_rows = minimal({v for v in geometry if strong(v)})
    weak_rows = minimal({v for v in geometry if not strong(v)})
    weak_b = minimal(
        {v for v, p in geometry.items() if not strong(v) and ("B", False) in p}
    )
    groups = strong_rows | weak_rows
    good = strong_rows | {A}
    arbitrary = groups | {A, D}
    for v in good:
        for opt in [v, add(v, T)]:
            assert sig(opt) >= 0 and max(u - t for t, u in pairwise(opt)) <= 7
    verify(
        "Strong plus arbitrary",
        [(strong_rows, True), (arbitrary, True)],
        (good, True),
        3,
    )
    verify(
        "Grouped plus D with six direct A",
        [(groups, True), ({D}, False)] + [({A}, False)] * 6,
        (good, True),
        8,
    )
    verify("Weak B with ordinary A", [(weak_b, True)], ({A}, True), 2)
    verify(
        "Two D plus strong, x at most three",
        [({D}, False), ({D}, True), (strong_rows, True)],
        (good, True),
        5,
        3,
    )
    print("All checks passed")


if __name__ == "__main__":
    main()
