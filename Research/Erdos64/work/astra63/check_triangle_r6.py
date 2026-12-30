"""Physical menus and simultaneous reconnection controls for triangle_r6.md."""

from itertools import combinations, product

BASE = {
    "T": "01 12 20",
    "R4": "01 12 20 13 34 45 50 46 63",
    "R5": "01 12 20 13 34 45 50 26 64",
    "R6": "01 12 20 13 34 45 50 56 67 73",
}
PORT = {
    "T": (0, 1, 2),
    "R4": (2, 5, 6),
    "R5": (3, 5, 6),
    "R6": (6, 7, 2, 4),
    "F": (6, 7, 12, 14),
}
LOGICAL = {
    "T": (0, 0, 0),
    "R4": (0, 1, 2),
    "R5": (0, 1, 2),
    "R6": (0, 0, 1, 2),
    "F": (7, 7, 2, 6),
}
MATCH = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))


def edges(name, delta=0):
    return [(int(s[0]) + delta, int(s[1]) + delta) for s in BASE[name].split()]


def adjacency(pairs):
    out = {}
    for a, b in pairs:
        assert a != b and b not in out.get(a, [])
        out.setdefault(a, set()).add(b)
        out.setdefault(b, set()).add(a)
    return out or {0: set()}


def paths(g, s, t):
    todo = [(s,)]
    while todo:
        p = todo.pop()
        if p[-1] == t:
            yield p
        else:
            todo.extend(p + (v,) for v in sorted(g[p[-1]]) if v not in p)


def menus(g, terminals):
    routes = {
        (i, j): list(paths(g, terminals[i], terminals[j]))
        for i, j in combinations(range(len(terminals)), 2)
    }
    prices = {k: {len(p) for p in opts} for k, opts in routes.items()}
    dual = []
    if len(terminals) == 4:
        for i, j, k, l in MATCH:
            totals = {
                len(p) + len(q)
                for p in routes[i, j]
                for q in routes[k, l]
                if set(p).isdisjoint(q)
            }
            dual.append(totals)
    return prices, dual


def check_cycle(g):
    # Delete each edge and inspect all complementary end paths.
    for a in g:
        for b in g[a]:
            if a < b:
                for p in paths(g, a, b):
                    if len(p) > 2:
                        assert len(p) & (len(p) - 1) != 0


def spec(name, a, b):
    q = tuple(sorted((a, b)))
    if name == "T":
        return {2, 3}
    if name == "R4":
        return set(range(4 if q == (2, 6) else 3, 8))
    if name == "R5":
        return set(range(3, 8))
    if name == "R6":
        if q == (2, 4):
            return {4, 5, 7, 8}
        if q == (6, 7):
            return {2, 5, 6, 7}
        if q[0] == 2:
            return set(range(4, 9))
        return {3, 4, 6, 7, 8}
    if q == (6, 7):
        return {2, 5, 6, 7, 9, 10, 12, 13, 14, 15}
    if q == (12, 14):
        return {4, 5, 7, 8, 11, 12, 13, 14, 15, 16}
    return set(range(7 if q[1] == 12 else 6, 17))


def logical_spec(name, i, j):
    if name == "T":
        return {1}
    if name in ("R6", "F") and (i, j) == (0, 1):
        return {1}
    if name == "F":
        return set(range(4, 8 if (i, j) == (2, 3) else 9))
    return {2, 3}


def drawings():
    all_states = []
    parallel = []
    for name, sites in PORT.items():
        proxy = [] if name == "T" else edges("T")
        if name == "F":
            proxy = edges("R4") + [(7, 5)]
        qgraph = adjacency(proxy)
        assert all(len(qgraph[u]) + LOGICAL[name].count(u) in (3, 4) for u in qgraph)
        check_cycle(qgraph)
        logical, qdual = menus(qgraph, LOGICAL[name])
        for crossed in range(2 if name == "F" else 1):
            if name == "F":
                physical = (
                    edges("R6")
                    + edges("R6", 10)
                    + [(2, 16 + crossed), (4, 17 - crossed)]
                )
            else:
                physical = edges(name)
            g = adjacency(physical)
            assert all(len(g[u]) + sites.count(u) == 3 for u in g)
            check_cycle(g)
            true, pdual = menus(g, sites)
            for (i, j), vals in true.items():
                assert vals == spec(name, sites[i], sites[j])
                assert logical[i, j] == logical_spec(name, i, j)
                if name != "F":
                    parallel.append((name, {sites[i], sites[j]}, vals))
                for q in logical[i, j]:
                    all_states.append((name, i, j, q, vals))
            if name == "F":
                assert qdual == [set(range(5, 9)), set(), set()]
                assert pdual == [{6, 7, *range(9, 16)}, {14, 15, 16}, {14, 15, 16}]
            if name == "R6":
                assert qdual == [{3}, set(), set()]
                assert pdual == [{6, 7}, {7, 8}, {7, 8}]
            if pdual:
                # A currently connected cycle with same-side pairing
                # has a nonzero exterior pairing code. Check either exterior.
                usable = pdual[0] | (pdual[1] & pdual[2])
                for exterior in (1, 2):
                    assert usable <= set().union(
                        *(p for i, p in enumerate(pdual) if i != exterior)
                    )
                for q in qdual[0]:
                    all_states.append((name, -1, -1, q, usable))
            print(
                name,
                "crossed",
                crossed,
                "pair_count",
                len(true),
                "logical_pairings",
                qdual,
                "physical_pairings",
                pdual,
            )
    open_pairs = []
    for (a, p, v), (b, q, w) in product(parallel, repeat=2):
        if not any(x + y in (4, 8, 16) for x in v for y in w):
            open_pairs.append((a, p, b, q))
            assert a == b == "R6" and (p, q) in (({2, 4}, {6, 7}), ({6, 7}, {2, 4}))
    assert len(open_pairs) == 2
    print("ordered_parallel_pairs", open_pairs)
    return all_states


def arithmetic(states):
    failures = {}
    zero_codes = 0
    for name, i, j, q, prices in states:
        delta = {v - 2 * q for v in prices}
        if 0 not in delta:
            assert (name, i, j, q) in (("R6", 2, 3, 3), ("F", 2, 3, 5))
            failures[name] = delta
        else:
            zero_codes += 1
            if not delta & {-1, 1}:
                assert name in ("R6", "F") and (i, j) == (0, 1) and q == 1
                assert {0, 3, 4, 5} <= delta
            if not delta & {-1, 2, 3}:
                assert name == "T" and q == 1 and 1 in delta
    for n in (2, 3):
        for seq in product(failures.values(), repeat=n):
            assert any(sum(steps) == 0 for steps in product(*seq))
    total = {0}
    for j in range(1, 140):
        total = {a + b for a in total for b in (0, 3, 4, 5)}
        assert total == {0, *range(3, 5 * j + 1)}
        if j >= 5:
            assert 2 * j + 4 in total
    print("zero_codes", zero_codes, "exceptions", failures)
    print("merged_extra_counts", 139)


if __name__ == "__main__":
    arithmetic(drawings())
