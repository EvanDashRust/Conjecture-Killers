"""Two independent route enumerations and small obstruction controls.

Only the 17 sites, the owner and specified terminal incidences are used.
The labels printed for a route are its internal vertices. 0 is the owner.
"""
from itertools import combinations, permutations
from pathlib import Path

WORD = "DAAAVVAAVVXXVVAAD"
OWNER = {i for i, c in enumerate(WORD, 1) if c in "DV"}
FREE = {i for i, c in enumerate(WORD, 1) if c in "DA"}
FIVE = (3, 4, 7, 8, 15)
SEVEN = (2, 3, 4, 7, 8, 15, 17)


def link(g, u, v):
    assert u != v and v not in g.get(u, ())
    g.setdefault(u, set()).add(v)
    g.setdefault(v, set()).add(u)


def local():
    g = {}
    for i in range(1, len(WORD)):
        link(g, i, i+1)
    for i in OWNER:
        link(g, 0, i)
    return g


def dfs(g, x, y):
    stack = [(x,)]
    while stack:
        p = stack.pop()
        if p[-1] == y:
            yield p
        else:
            for v in g[p[-1]].difference(p):
                stack.append(p + (v,))


def interval(x, y):
    return tuple(range(x, y+1)) if x <= y else tuple(range(x, y-1, -1))


def by_owner(x, y):
    yield interval(x, y)
    for i, j in permutations(OWNER, 2):
        p, q = interval(x, i), interval(j, y)
        if set(p).isdisjoint(q):
            yield p + (0,) + q


def routes():
    g = local()
    out = {}
    for i, j in combinations(sorted(FREE), 2):
        enumerated = set(dfs(g, i, j))
        assert enumerated == set(by_owner(i, j))
        for p in enumerated:
            assert len(set(p)) == len(p) and p[0] == i and p[-1] == j
            assert all(y in g[x] for x, y in zip(p, p[1:]))
        out[i, j] = {len(p)+1: p for p in sorted(enumerated, reverse=True)}
    return out


def kind(M):
    if {8, 12, 16} <= M.keys():
        return "A"
    if {6, 10, 14, 18} <= M.keys():
        for d in (4, 8, 16):
            if d in M:
                return f"B{d}"
    return "-"


def all_cycle_lengths(g):
    lengths = set()
    for i in g:
        stack = [(i,)]
        while stack:
            p = stack.pop()
            if len(p) >= 3 and i in g[p[-1]]:
                lengths.add(len(p))
            for v in g[p[-1]].difference(p):
                if v > i:
                    stack.append(p + (v,))
    return sorted(lengths)


def control(name, g):
    cycles = all_cycle_lengths(g)
    print(name, "cycle lengths", cycles)
    assert all(n & (n-1) for n in cycles)


def add_path(g, x, y, length):
    for _ in range(length-1):
        z = max((*g, x, y)) + 1
        link(g, x, z)
        x = z
    link(g, x, y)


def controls():
    g = local()
    for i in FREE:
        # Combine 1 with 4, and 15 with 16. Other contacts are distinct.
        link(g, i, 100 + {4: 1, 16: 15}.get(i, i))
    control("Seven distinct contacts", g)
    g = {i: set() for i in range(4)}
    for v in (1, 2, 3):
        for n in (2, 4):
            add_path(g, 0, v, n)
    control("Overlapping link regions", g)
    g = {i: set() for i in range(3)}
    for i, d in enumerate((2, 2, 16)):
        for n in (d, 2*d):
            add_path(g, i, (i+1) % 3, n)
    control("Inconsistent scales", g)
    g = {i: set() for i in range(5)}
    for v in (1, 2, 3):
        add_path(g, 0, v, 2)
    for v in (2, 3):
        add_path(g, v, 4, 4)
    control("Missing lateral passage", g)


if __name__ == "__main__":
    menus = routes()
    print("owner contacts", sorted(OWNER))
    print("free sites", sorted(FREE))
    paper = Path(__file__).with_name("Passage.md").read_text().splitlines()
    print("Ten radial and lateral checks")
    for pair in combinations(FIVE, 2):
        M = menus[pair]
        assert {8, 16} <= M.keys()
        hops = []
        for length in (8, 16):
            route = M[length]
            pos = route.index(0)
            hops.append(f"{route[pos-1]},{route[pos+1]}")
        assert f"|{pair[0]},{pair[1]}|{hops[0]}|{hops[1]}|" in paper, pair
        print(*pair, ":", *M[8], "|", *M[16])
    print("Twenty-one mixed checks")
    for pair in combinations(SEVEN, 2):
        M = menus[pair]
        assert kind(M) != "-"
        print(*pair, kind(M), ":", *sorted(M))
    for i, x in enumerate(SEVEN[:-1]):
        cells = [""]*i + [kind(menus[x, y]) for y in SEVEN[i+1:]]
        assert f"|{x}|" + "|".join(cells) + "|" in paper, cells
    for name, test in (("8 and 16", lambda M: {8, 16} <= M.keys()),
                       ("A or B", lambda M: kind(M) != "-")):
        good = [C for k in range(1, len(FREE)+1)
                for C in combinations(sorted(FREE), k)
                if all(test(menus[pair]) for pair in combinations(C, 2))]
        print(name, "largest", [C for C in good if len(C) == len(good[-1])])
    controls()
