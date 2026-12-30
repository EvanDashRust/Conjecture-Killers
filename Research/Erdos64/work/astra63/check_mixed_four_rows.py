"""Physical and arithmetic controls for mixed_four_rows.md. Standard library."""

from collections import deque
from fractions import Fraction
from itertools import combinations, product
from random import Random


def distance(g, start, absent=()):
    absent = set(absent)
    dist = {start: 0}
    q = deque([start])
    while q:
        v = q.popleft()
        for w in g[v]:
            if w not in dist and w not in absent:
                dist[w] = dist[v] + 1
                q.append(w)
    return dist


def girth(g):
    low = len(g) + 1
    for root in g:
        dist = {root: 0}
        parent = {root: None}
        q = deque([root])
        while q:
            v = q.popleft()
            for w in g[v]:
                if w not in dist:
                    dist[w] = dist[v] + 1
                    parent[w] = v
                    q.append(w)
                elif parent[v] != w:
                    low = min(low, dist[v] + dist[w] + 1)
    return low


def cyclic_cover():
    """The orientation is triangle index (i,x) to row (j,x+d_ij)."""
    matrix = ((0, 0, 0), (0, 1, 26), (0, 22, 14))
    adj = {i: set() for i in range(186)}
    for i, j, x in product(range(3), range(3), range(31)):
        v = 31 * i + x
        w = 93 + 31 * j + (x + matrix[i][j]) % 31
        adj[v].add(w)
        adj[w].add(v)
    assert girth(adj) == 12 and len(distance(adj, 0)) == 186
    return adj


def graph():
    # Take a two-sheet lift crossing just one seam. Two distant exterior rows
    # are split into matched pairs and connected into one path of order four.
    base = cyclic_cover()
    adj = {}

    def add(v, w):
        adj.setdefault(v, set()).add(w)
        adj.setdefault(w, set()).add(v)

    rows = {}
    for b in (0, 1):
        for k in range(93):
            tri = [("T", b, k, i) for i in range(3)]
            for i in range(3):
                add(tri[i], tri[i - 1])
        for r in range(93):
            idx = 93 + r
            left = ("Y", b, r, 0)
            right = ("Y", b, r, int(r == 2))
            if left != right:
                add(left, right)
            row = rows[b, r] = {}
            for j, k in enumerate(sorted(base[idx])):
                side = b ^ int(k == r == 0)
                tip = ("T", side, k, sorted(base[k]).index(idx))
                x = left if j < 2 else right
                add(tip, x)
                row[side, k] = (tip, x)
    p, q = ("Y", 0, 2, 1), ("Y", 1, 2, 1)
    assert distance(adj, p)[q] > 15
    add(p, q)
    assert len(adj) == 746 and all(len(v) == 3 for v in adj.values())
    assert len(distance(adj, p)) == 746
    # Any cycle avoiding pq and not wholly in a triangle projects to a
    # closed non-backtracking walk of the base cover. Splitting a row into
    # two vertices cannot shorten it. Also check the short lengths directly.
    eligible = []

    def visit(path):
        last = path[-1]
        if len(path) >= 3 and path[0] in adj[last] and path[1] < last:
            eligible.append(len(path))
        if len(path) < 16:
            for y in adj[last]:
                if y > path[0] and y not in path:
                    visit(path + (y,))

    for v in adj:
        visit((v,))
    assert set(eligible).isdisjoint({4, 8, 16})
    print(
        "host_order",
        len(adj),
        "short_lengths",
        sorted(set(eligible)),
        "circles_or_paths",
        184 + 1,
    )
    return adj, rows


def check_three_connected(g):
    # In each one-site deletion, exclude cut vertices by the usual
    # low-link criterion. Vertices are actual graph sites.
    def after(removed):
        low, depth = {}, {}

        def search(x, parent):
            depth[x] = low[x] = len(depth)
            branches = 0
            for v in g[x]:
                if v in (removed, parent):
                    continue
                if v in depth:
                    low[x] = min(low[x], depth[v])
                else:
                    branches += 1
                    search(v, x)
                    if parent is not None:
                        assert low[v] < depth[x]
                    low[x] = min(low[x], low[v])
            if parent is None:
                assert branches <= 1

        search(next(v for v in g if v != removed), None)
        assert len(depth) == len(g) - 1

    for v in g:
        after(v)
    print("2_connected_single_deletions", len(g))


def physical():
    g, rows = graph()
    check_three_connected(g)
    # Select two classes of triangle labels on the first sheet.
    active = {(0, i) for i in range(31, 93)}
    donor = {u: {} for u in active}
    used = set()
    for row in rows.values():
        good = set(row) & active
        assert len(good) in (0, 2)
        if not good:
            continue
        a, b = sorted(good)
        x, u = row[a]
        y, v = row[b]
        connector = (x, u, y) if u == v else (x, u, v, y)
        assert used.isdisjoint(connector)
        used.update(connector)
        assert b not in donor[a] and a not in donor[b]
        donor[a][b] = connector
        donor[b][a] = connector[::-1]
    assert all(len(x) == 3 for x in donor.values())
    cycle = [
        (0, i) for i in [33, 64, 52, 62, 31, 72, 41, 82, 39, 70, 58, 68, 37, 78, 35, 76]
    ]
    path = []
    for i, v in enumerate(cycle):
        prev = cycle[i - 1]
        nxt = cycle[(i + 1) % len(cycle)]
        lead = donor[v][nxt]
        enter = donor[prev][v][-1]
        assert enter != lead[0]
        path.append(enter)
        if len(lead) == 3:
            w = 3 - enter[-1] - lead[0][-1]
            path.append(("T", *v, w))
        path.extend(lead[:-1])
    assert len(set(path)) == len(path) == 64
    assert all(path[i - 1] in g[v] for i, v in enumerate(path))
    print(
        "donor_order",
        len(donor),
        "donor_girth",
        girth(donor),
        "input_cycle",
        len(cycle),
        "lift",
        len(path),
    )
    print(
        "lift_vertices",
        " ".join(
            "".join(map(str, v[:2])) + "." + str(v[2]) + "." + str(v[3]) for v in path
        ),
    )


def paths():
    total = 0
    for n in range(1, 12):
        contacts = (
            [0] * 3 if n == 1 else [0, 0] + list(range(1, n - 1)) + [n - 1, n - 1]
        )
        for z in range(0, len(contacts) + 1, 2):
            for chosen in combinations(range(len(contacts)), z):
                used = set()
                for i, j in zip(chosen[::2], chosen[1::2]):
                    path = set(range(contacts[i], contacts[j] + 1))
                    assert path.isdisjoint(used)
                    used.update(path)
                total += 1
    print("even_row_choices", total)


def tree_rows():
    total = trees = 0
    for n in range(2, 7):
        for code in product(range(n), repeat=n - 2):
            degree = [1 + code.count(i) for i in range(n)]
            if max(degree) > 3:
                continue
            g = [set() for _ in range(n)]
            for x in code:
                v = degree.index(1)
                g[x].add(v)
                g[v].add(x)
                degree[v] -= 1
                degree[x] -= 1
            v, w = [i for i, d in enumerate(degree) if d]
            g[v].add(w)
            g[w].add(v)
            sockets = [i for i in range(n) for _ in range(3 - len(g[i]))]
            trees += 1
            parent = {0: None}
            order = [0]
            for v in order:
                for w in sorted(g[v]):
                    if w != parent[v]:
                        parent[w] = v
                        order.append(w)
            for mask in range(1 << len(sockets)):
                if mask.bit_count() % 2:
                    continue
                used = [0] * n
                for i, site in enumerate(sockets):
                    used[site] += (mask >> i) & 1
                selected = [set() for _ in range(n)]
                for v in reversed(order[1:]):
                    if (used[v] + len(selected[v])) % 2:
                        w = parent[v]
                        selected[v].add(w)
                        selected[w].add(v)
                assert all(used[v] + len(selected[v]) in (0, 2) for v in order)
                seen = set()
                for v in order:
                    if v in seen or not used[v]:
                        continue
                    reached = {v}
                    nodes = [v]
                    for x in nodes:
                        for y in selected[x] - reached:
                            nodes.append(y)
                            reached.add(y)
                    assert seen.isdisjoint(reached)
                    seen |= reached
                    assert sum(used[x] for x in reached) == 2
                    assert len(nodes) == len(reached)
                total += 1
    print("tree_rows", trees, "even_choices", total)


def near_pencil():
    # Enumerate the possible non-singleton rows of a complete linear
    # incidence relation by covering pairs exactly once.
    def families(k):
        pairs = frozenset(combinations(range(k), 2))
        rows = [
            (frozenset(row), frozenset(combinations(row, 2)))
            for t in range(2, k + 1)
            for row in combinations(range(k), t)
        ]

        def extend(uncovered):
            if not uncovered:
                yield ()
                return
            pair = min(uncovered)
            for row, block in rows:
                if pair in block and block <= uncovered:
                    for tail in extend(uncovered - block):
                        yield (row, *tail)

        yield from extend(pairs)

    total = passing = 0
    for k in range(4, 8):
        for rows in families(k):
            total += 1
            if any(
                not any(len(R & set(C)) >= 3 for R in rows)
                for C in combinations(range(k), 4)
            ):
                continue
            high = max(map(len, rows))
            assert high >= k - 1
            assert sum(len(r) - 1 for r in rows) == (k - 1 if high == k else 2 * k - 3)
            passing += 1
    print("complete_linear_families", total, "without_independent_four", passing)


def angle():
    h = Fraction(1, 2)
    cells = [
        ("star", (1, 1, 1), (1, 1, 1), ((2,), (2,), (2,))),
        ("triangle", (h, h, h), (1, 1, 1), ((1, 2), (1, 2), (1, 2))),
        ("assigned", (0, 1, 1), (1, 1, 1), ((1, 2), (1, 2), (1, 2))),
        ("part", (h, h, 3 * h), (1, 1, 1), ((1, 2), (2,), (2,))),
        ("six", (2, 2, 2), (2, 2, 2), ((4,), (4,), (4,))),
        ("seven", (h, 3 * h, 3 * h), (h, 3 * h, 3 * h), ((2,), (2,), (3,))),
    ]
    for name, x, y, options in cells:
        for (a, b), ps in zip(combinations(range(3), 2), options):
            assert min(ps) <= x[a] + x[b] and max(ps) >= y[a] + y[b], name
            assert tuple(range(min(ps), max(ps) + 1)) == ps
    paths = [
        ([1, 1, 1], [1, 1, 1], [0, 0, 0]),
        ([h] * 4, [1] * 4, [0, 0, 1, 1]),
        ([1, 1, 0, 0], [1] * 4, [0, 0, 1, 1]),
        ([0, 0, 1, 0, 0], [1] * 5, [0, 0, 1, 2, 2]),
    ]
    for x, y, where in paths:
        for a, b in combinations(range(len(x)), 2):
            assert x[a] + x[b] <= 2 - abs(where[a] - where[b]) <= y[a] + y[b]
    print("cell_tables", len(cells), "row_tables", len(paths))


def parity():
    rng = Random(407)
    tested = 0
    for r in range(2, 9):
        for _ in range(100):
            active = [
                [rng.randrange(r) for _ in range(rng.randint(1, 2))]
                for _ in range(3 * rng.randint(1, 3))
            ]
            representative = list(range(r))
            for pair in active:
                if len(pair) == 2:
                    a, b = map(representative.__getitem__, pair)
                    representative = [a if z == b else z for z in representative]
            for _ in range(5):
                outside = rng.randrange(1 << r)
                v = outside
                for pair in active:
                    v ^= 1 << pair[0]
                compressed = 0
                for i in range(r):
                    if (v >> i) & 1:
                        compressed ^= 1 << representative[i]
                best = r
                for choice in product(*active):
                    state = outside
                    for j in choice:
                        state ^= 1 << j
                    best = min(best, state.bit_count())
                assert compressed.bit_count() == best
                tested += 1
    print("affine_switch_tests", tested)


def signed():
    tested = 0
    for h in range(4, 17, 2):
        for bits in product((0, 1), repeat=h):
            double = sum(b and bits[i - 1] for i, b in enumerate(bits))
            d = sum(bits)
            long = h - d
            if double <= 1 or (h % 4 == 0 and d % 2 == 0 and double <= 3):
                assert d <= long
                assert 3 * h + long - d <= 4 * h <= 4 * h + long - d
                tested += 1
    print("adjacent_triangle_patterns", tested)
    for j in range(7, 25):
        girth_base = 3 * (1 << j)
        cycle = 4 * (1 << j)
        b = cycle // 2 + 1
        depth = girth_base // 8 - 1
        assert depth - 1 > (4 * b + 6).bit_length()
        assert cycle < 3 * cycle // 2 - 1 < 2 * cycle - 2 < 2 * cycle
    print("mixed_obstruction_parameters", 18)


if __name__ == "__main__":
    paths()
    tree_rows()
    near_pencil()
    angle()
    parity()
    signed()
    physical()
