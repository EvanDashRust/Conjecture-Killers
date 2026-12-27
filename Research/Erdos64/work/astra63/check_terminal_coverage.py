"""Finite checks of the exact edge moves, Python 3.10+."""
from collections import Counter
from itertools import combinations, product
from random import Random

assert __debug__


def degree_switch(stats):
    for d in range(5, 41):
        for b in range(3, d - 1):
            before = (2, 3, d, b)
            after = (3, 2, d - 1, b + 1)
            change = sum(v*v for v in after) - sum(v*v for v in before)
            assert sum(after) == sum(before)
            assert change == 2 * (b - d + 1) < 0
            stats["strict square decreases"] += 1
        # Target equals the old low end. One extra incident edge removed.
        assert d - 2 >= 3
    for d, e, f, case in product((3, 4, 5), range(4, 9), range(4, 9),
                                 ("left", "right", "cubic", "high")):
        if d != 3 and case != "cubic":
            continue
        vals = [e-1, f-1]
        if d == 3:
            if case in ("left", "right"):
                vals[int(case == "right")] -= 1
            else:
                vals.append(2 if case == "cubic" else 3)
        else:
            vals.append(d-2)
        assert min(vals) >= 2 and vals.count(2) <= 1
        stats["entry deletion budgets"] += 1


def path_lengths(G, a, b):
    out = Counter()
    stack = [(a, {a})]
    while stack:
        u, S = stack.pop()
        if u == b:
            out[len(S) - 1] += 1
        else:
            for v in G[u] - S:
                stack.append((v, S | {v}))
    return out


def through(G, c, edge=None):
    # Unoriented cycles at c by one fixed ordering of the two neighbors.
    out = Counter()
    for u in G[c]:
        stack = [(u, {c, u})]
        while stack:
            v, S = stack.pop()
            if c in G[v] and u < v and (edge is None or edge in (u, v)):
                out[len(S)] += 1
            for w in G[v] - S:
                stack.append((w, S | {w}))
    return out


def openings(G, stats):
    # 0 is a defect with neighbors 1 and 2. Other degrees arbitrary.
    for x in range(3, len(G)):
        link = Counter()
        for p in (1, 2):
            B = [row - {0} for row in G]
            for k, count in path_lengths(B, p, x).items():
                link[k + 2] += count
        K = [set(row) for row in G]
        K[0].add(x)
        K[x].add(0)
        assert through(K, 0, x) == link
        stats["new edge tests"] += 1
        stats["new edge cycles"] += sum(link.values())
    for targets in ((0, 3), (1, 2, 3)):
        center = len(G)
        K = [set(row) for row in G] + [set(targets)]
        for x in targets:
            K[x].add(center)
        expected = Counter()
        for u, v in combinations(targets, 2):
            for k, count in path_lengths(G, u, v).items():
                expected[k + 2] += count
        assert through(K, center) == expected
        stats["apex tests"] += 1
        stats["new apex cycles"] += sum(expected.values())


def main():
    rng = Random(640408)
    stats = Counter()
    degree_switch(stats)
    for n in (6, 7, 8, 9):
        E = tuple(combinations(range(1, n), 2))
        masks = range(1 << len(E)) if n == 6 else [
            rng.getrandbits(len(E)) for _ in range(64)]
        for mask in masks:
            G = [set() for _ in range(n)]
            for a, b in ((0, 1), (0, 2)) + E:
                if a == 0 or mask & (1 << E.index((a, b))):
                    G[a].add(b)
                    G[b].add(a)
            openings(G, stats)
    for D, g in product((4, 8, 16, 32, 64, 128), range(1, 100)):
        whole = 2 * (D - 2) + g + 2
        if g == 2:
            assert whole == 2 * D
        if 1 <= g <= D:
            assert (not (whole & (whole - 1))) == (g == 2)
        stats["alignment tests"] += 1
    for key in sorted(stats):
        print(key, stats[key])
    print("PASS local degree and path identities only")


if __name__ == "__main__":
    main()
