"""Controls for r2_negative.md. Run beside check_triangle_r6.py."""

from collections import Counter
from itertools import combinations, permutations, product

from check_triangle_r6 import BASE, adjacency, edges, paths

BASE.update({"R2": "01 12 20 13 34 45 50", "X": "01 12 23 34 40 25 56 60"})
P = {
    "T": (0, 1, 2),
    "R2": (2, 3, 4, 5),
    "X": (1, 3, 4, 5, 6),
    "R4": (2, 5, 6),
    "R5": (3, 5, 6),
    "R6": (2, 4, 6, 7),
}
A = {("R2", (3, 4)), ("R2", (4, 5)), ("X", (3, 4)), ("X", (5, 6)), ("R6", (6, 7))}
D = {("R2", (2, 4)), ("X", (3, 6)), ("X", (4, 5)), ("R6", (2, 4))}
stats = Counter()


def sums(a, b):
    return {p + q for p, q in product(a, b)}


def prices(g, ab, cd=None):
    paths1 = list(paths(g, *ab))
    if cd is None:
        return {len(p) for p in paths1}
    return {
        len(p) + len(q)
        for p, q in product(paths1, paths(g, *cd))
        if set(p).isdisjoint(q)
    }


def check(kind, q, menu):
    s = {v - 2 * q for v in menu}
    assert min(s) <= 0
    assert all(b - a <= 3 for a, b in zip(sorted(s), sorted(s)[1:]))
    if q > 3 and q % 3 != 0:
        assert max(s) >= 2
    if q < 3 and max(s) <= 1:
        assert max(s) == 1 and (q == 1 or menu in ({4, 5}, {3, 4, 5}))
    if kind == "ordinary":
        assert 0 in s and s & {-1, 1}, (kind, q, menu)
        assert s & {1, 2} or q % 3 == 0
    elif kind == "rigid":
        assert {0, 3} <= s
    elif kind == "negative":
        assert {-1, -2} <= s and q == 3
    elif kind == "exception":
        assert {1, -1} <= s and s & {-2, 2}
    else:
        assert kind == "special" and {-2, 1, 2} <= s
    stats[kind] += 1


def physical():
    menu = {}
    for k, sites in P.items():
        g = adjacency(edges(k))
        for pair in combinations(sites, 2):
            u = menu[k, pair] = prices(g, pair)
            if k == "T":
                check("ordinary", 1, u)
            elif (k, pair) in A and (k, pair) != ("R2", (4, 5)):
                check("rigid", 1, u)
            else:
                for q in (2, 3):
                    label = "ordinary"
                    if k == "R2":
                        if q == 3 and pair in ((2, 4), (3, 5)):
                            label = "negative"
                        if q == 2 and pair == (4, 5):
                            label = "special"
                    elif ((k, pair) in D and q == 3) or (
                        k == "X" and pair in ((3, 5), (4, 6)) and q == 2
                    ):
                        label = "exception"
                    check(label, q, u)
                    if q == 2 and max(u) <= 5:
                        assert k == "R2" and pair in ((2, 4), (3, 5))
    check("special", 2, menu["R6", (6, 7)])
    check("ordinary", 3, menu["R6", (6, 7)])
    x = adjacency(edges("X"))
    check("rigid", 2, prices(x, (3, 4), (5, 6)))
    for l, r in [((3, 4), (5, 6)), ((5, 6), (3, 4))]:
        for i in r:
            check("ordinary", 3, prices(x, l, (1, i)))
    check("ordinary", 3, prices(adjacency(edges("R2")), (3, 4), (2, 5)))
    check("ordinary", 3, prices(adjacency(edges("R6")), (6, 7), (2, 4)))
    for a, b in [(2, 4), (4, 2)]:
        assert 8 in prices(adjacency(edges("R6")), (6, a), (7, b))
    for k, l in product(menu, repeat=2):
        if not sums(menu[k], menu[l]) & {4, 8, 16}:
            assert k in A and l in D or l in A and k in D
            stats["double"] += 1
    # Two different TAA triangles prescribing distinct A pairs at R2.
    assert 16 in sums(sums({5, 6}, {5, 6}), sums({2, 3}, menu["R2", (3, 5)]))
    assert 16 in sums(sums(menu["R2", (3, 5)], menu["R2", (3, 5)]), {6})
    return menu


def links():
    for u, v in product(["R2", "R6"], ["R2", "X", "R6"]):
        free = {"R2": (3, 5), "R6": (6, 7)}[u]
        other = {"R2": (12, 15), "X": (11, 15, 16), "R6": (12, 14)}[v]
        low, high = {
            ("R2", "R2"): (6, 12),
            ("R2", "X"): (7, 13),
            ("R2", "R6"): (7, 14),
            ("R6", "R2"): (7, 14),
        }.get((u, v), (7, 13))
        for i, j in permutations((16, 17) if v == "R6" else (13, 14)):
            g = adjacency(edges(u) + edges(v, 10) + [(2, i), (4, j)])
            for a, b in product(free, other):
                p = prices(g, (a, b))
                assert set(range(low, high + 1)) <= p
                for q in (4, 5, 6):
                    check("ordinary", q, p)
                    assert 2 * q - 1 in p
                    stats["link"] += 1
                if v == "X" and b == 11:
                    p = prices(g, (a, b), (15, 16))
                    if u == "R2":
                        assert set(range(7, 13)) <= p
                    for q in (5, 6):
                        check("ordinary", q, p)
                        assert 2 * q - 1 in p
                        stats["second"] += 1


def pivot(menu):
    total = {0}
    for j in range(1, 13):
        total = sums(total, {2, 5, 6})
        if j < 2:
            continue
        assert set(range(2 * j + 6, 6 * j + 1)) <= total
        for (kind, _), p in menu.items():
            values = sums(total, p)
            if j >= 7:
                l, h = 2 * j + 6 + min(p), 6 * j + max(p)
                assert h >= 2 * l - 2 and set(range(l, h + 1)) <= values
            if j == 2 and kind == "T":
                assert 16 in sums(sums(p, {2, 5, 6}), {7})
            else:
                assert any(not (v & (v - 1)) for v in values)
            stats["pivot"] += 1


def packets():
    misses = [{-2, -1, 1}, {-1, 1, 2}, {-2, 1, 2}]
    for j in (2, 3):
        for choices in product(misses, repeat=j):
            p = {0}
            for d in choices:
                p = sums(p, d)
            assert 0 in p and p & {1, 2}
            stats["packets"] += 1


def leftover_tests(menu):
    p = {0}
    for site, ports in [("R2", (2, 4))] * 2 + [("X", (3, 5))] * 3 + [("T", (0, 1))]:
        p = sums(p, menu[site, ports])
    assert p == set(range(19, 32))
    for n in range(2, 65):
        for rich in range(n):
            k = 3 * n + 3 * rich + (n - 1 - rich)
            assert k % 2
            stats["odd_terminal_cases"] += 1
    for m in range(3):
        k = 7 + 3 * m
        assert k & (k - 1)
    print("two-negative physical range", min(p), max(p))


if __name__ == "__main__":
    m = physical()
    pivot(m)
    leftover_tests(m)
    links()
    packets()
    for k in sorted(stats):
        print(k, stats[k])
