"""Physical and arithmetic checks of the adjacent T pair argument."""

from itertools import combinations, combinations_with_replacement, pairwise

DATA = {
    "X": ("01 12 23 34 40 25 56 60", "13456"),
    "R2": ("01 12 20 13 34 45 50", "2345"),
    "R4": ("01 12 20 13 34 45 50 46 63", "256"),
    "R5": ("01 12 20 13 34 45 50 26 64", "356"),
    "R6": ("01 12 20 13 34 45 50 56 67 73", "2467"),
    "single": ("01 12 20", "012"),
    "pair": ("01 12 20 34 45 53 03", "1245"),
}


def table():
    out = set()
    for kind, (pairs, ports) in DATA.items():
        adj = {i: set() for i in pairs.replace(" ", "")}
        for a, b in pairs.split():
            adj[a].add(b)
            adj[b].add(a)
        for x, y in combinations(ports, 2):
            prices = set()
            todo = [x]
            while todo:
                path = todo.pop()
                if path[-1] == y:
                    prices.add(len(path))
                else:
                    todo.extend(path + w for w in adj[path[-1]] - set(path))
            if kind in ("single", "pair"):
                assert prices == ({2, 3} if int(y) < 3 or int(x) > 2 else {4, 5, 6})
            else:
                assert min(prices) <= 4 and max(prices) >= {"X": 6, "R2": 5}.get(
                    kind, 7
                )
                assert 4 in prices or {2, 5, 6} <= prices or {3, 5, 6} <= prices
            v = sorted(prices)
            assert max(b - a for a, b in pairwise(v)) <= 3
            for special in ((2, 3), (4, 5, 6)):
                assert any(a + b in (4, 8, 16) for a in special for b in v)
            out.add(tuple(v))
    return sorted(out)


def arithmetic(bank):
    # Every allowed menu contains one of the following submenus
    # preserving its maximum. Enumerate the physical menus themselves.
    for k in (4, 8):
        n = 0
        for selection in combinations_with_replacement(bank, k):
            if selection.count((2, 3)) == k:
                continue
            if sum(max(s) for s in selection) < 4 * k:
                continue
            options = 1
            for row in selection:
                new = 0
                for a in row:
                    new |= options << a
                options = new
            assert (options >> (4 * k)) & 1
            n += 1
        print("length", k, "nonweak_multisets_passing_charge", n)


def strings():
    run_count = 0
    for n in range(1, 151):
        for ring in (False, True):
            if ring and n < 5:
                continue
            pairs = {(v, v + 1) for v in range(0, n - 1, 2)}
            paired = {i for p in pairs for i in p}
            adj = {v: set() for v in range(n)}
            seam = [(v, v + 1) for v in range(n - 1)]
            if ring:
                seam.append((n - 1, 0))
            for a, b in seam:
                if (a, b) not in pairs:
                    adj[a].add(b)
                    adj[b].add(a)
            if n % 2 == 0:
                assigned = set()
                for a, b in seam:
                    if (a, b) in pairs:
                        continue
                    assert b // 2 not in assigned
                    assigned.add(b // 2)
                    assert b == 0 and ring or b > 0 and b < n - 1
            # Enumerate weak paths, recording matched ends whose available
            # nonmatching incidences must include a non-T exterior site.
            for a in adj:
                todo = [(a,)]
                while todo:
                    path = todo.pop()
                    tip = path[-1]
                    if len(path) >= 2:
                        assert len(path) <= 3
                        fixed = [v for v in (a, tip) if v in paired]
                        assert fixed
                        assert all(len(adj[v]) == 1 for v in fixed)
                        assert (3 * len(fixed) + (2 - len(fixed))) >= 2 * len(path)
                        run_count += 1
                    todo.extend((*path, x) for x in adj[tip] if x not in path)
    print("weak_sequences_of_length_at_least_two", run_count)


if __name__ == "__main__":
    menus = table()
    print("menus", len(menus))
    arithmetic(menus)
    strings()
