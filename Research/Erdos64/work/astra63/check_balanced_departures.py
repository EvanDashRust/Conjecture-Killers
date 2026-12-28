"""Dependency-free finite controls for balanced_departures.md and ratio_donors.md."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(64049)


def dyadic(n):
    return n >= 4 and not n & (n - 1)


def sum_prices(sets):
    z = {0}
    for a in sets:
        z = {x + y for x in z for y in a}
    return z


def holes_test():
    n = 0
    for top in range(1, 18):
        for mask in range(1 << (top - 1)):
            a = {top} | {i + 1 for i in range(top - 1) if mask >> i & 1}
            intervals = [set(range(i, 2 * i + 4)) for i in range(1, top) if 2 * i + 3 <= top]
            if any(i <= a for i in intervals):
                continue
            f = []
            for i in intervals:
                if i.isdisjoint(f):
                    f.append(max(i - a))
            assert a.isdisjoint(f)
            assert all(not i.isdisjoint(f) for i in intervals)
            assert all(z > 2 * x + 5 for x, z in zip(f, f[2:]))
            assert len(f) <= 2 * (top + 1).bit_length()
            n += 1
    return n


def menu_test():
    tests = gaps = balanced = 0
    for _ in range(2600):
        count = rng.randrange(1, 11)
        h = rng.randrange(3, 14)
        a = []
        for _ in range(count):
            w = rng.randrange(3, h + 1)
            j = rng.randrange(w)
            piece = {0, w, j, j + 1}
            piece.update(i for i in range(w) if rng.randrange(8) == 0)
            a.append(piece)
        g = max(y - x for m in a for x, y in zip(sorted(m), sorted(m)[1:]))
        e = (g - 1) * (h - 1)
        s = sum_prices(a)
        p = max(s)
        # Exhaust possible shifted totals, including the low- and high-side fringes.
        assert s.issuperset(range(e, p - e + 1))
        for nplus in range(count + 1):
            # Plus removes at least one at bottom, minus at least one at top.
            for x in range(nplus, p - (count - nplus) + 1):
                tests += 1
                if x not in s:
                    assert min(x, p - x) <= e
                    assert min(nplus, count - nplus) < e
                    gaps += 1
                if min(nplus, count - nplus) >= e:
                    assert x in s
                    balanced += 1
    return tests, gaps, balanced


def span(columns, indices):
    v = {0}
    for i in indices:
        v |= {x ^ columns[i] for x in v}
    return v


def independent(columns, indices):
    return len(span(columns, indices)) == 1 << len(indices)


def bases(columns, k):
    # Find maximum union by brute force over unused decisions via a tiny
    # state search. Only changing one list at a time is allowed.
    n = len(columns)
    state = tuple(frozenset() for _ in range(k))
    while True:
        seen = {state}
        todo = [state]
        unused_ever = set()
        grown = None
        while todo and grown is None:
            here = todo.pop()
            for x in set(range(n)).difference(*here):
                unused_ever.add(x)
                for j, group in enumerate(here):
                    def change(new_group):
                        return here[:j] + (new_group,) + here[j + 1:]
                    if independent(columns, group | {x}):
                        grown = change(group | {x})
                        break
                    for y in group:
                        alternative = group - {y} | {x}
                        alt = change(alternative)
                        if alt not in seen and independent(columns, alternative):
                            seen.add(alt)
                            todo.append(alt)
                if grown:
                    break
        if grown:
            state = grown
            continue
        u = unused_ever or set(range(n))
        v = span(columns, u)
        assert all(span(columns, b & u) == v for b in state)
        return [b & u for b in state], v


def rank_test():
    tests = functionals = 0
    for k in (1, 2, 3, 4):
        for r in range(1, 1 + min(4, 8 // k)):
            for _ in range(35):
                cols = [rng.randrange(1, 1 << r) for _ in range(k * r + rng.randrange(2))]
                lists, v = bases(cols, k)
                assert len(v) > 1
                assert sum(map(len, lists)) == len(set().union(*lists))
                for q in range(1 << r):
                    row = {i for i, c in enumerate(cols) if (q & c).bit_count() % 2}
                    counts = [len(row & b) for b in lists]
                    assert not any(counts) or all(counts)
                    functionals += 1
                tests += 1
    return tests, functionals


def donor_test():
    n = 0
    for b in range(4, 55):
        for x in range(1, 60):
            for z in (1, b - 1, b, 2 * b + 1, 17 * x):
                y = (16 * b + 1) * x + z
                k = y // (2 * b)
                assert k >= 2 and 2 * k * b <= y
                assert 2 * b * (2 * k - 1 - x) >= y
                assert 2 * b * (y - (k * b - 1)) >= y
                for old_j in range(3):
                    assert k * b + old_j < y + 1 + old_j
                    n += 1
    return n


def graph_example():
    # Two real modules with extra internal bivalents. All four installations
    # are simple. The old and new contact vertices have two incidences per module.
    out = {}
    for choices in product((0, 1), repeat=2):
        adj = {i: set() for i in range(3)}
        def edge(u, v):
            assert u != v and v not in adj[u]
            adj[u].add(v)
            adj[v].add(u)
        def path(u, v, length):
            sites = [u]
            for _ in range(length - 1):
                w = len(adj)
                adj[w] = set()
                edge(sites[-1], w)
                sites.append(w)
            edge(sites[-1], v)
            return sites + [v]
        for i, choice in enumerate(choices):
            if choice:
                path(i, i + 1, 5)
                path(i, i + 1, 5)
            else:
                a = path(i, i + 1, 3)
                path(a[1], a[2], 2)
                path(i, i + 1, 6)
        path(0, 2, 5)
        assert [len(adj[i]) for i in range(3)] == [3, 4, 3]
        lengths = Counter()
        def cycles(start, u, visited):
            for v in adj[u]:
                if v == start and len(visited) >= 3:
                    lengths[len(visited)] += 1
                if v > start and v not in visited:
                    cycles(start, v, visited | {v})
        for v in adj:
            cycles(v, v, {v})
        assert all(k % 2 == 0 for k in lengths.values())
        occupied = sorted(k for k in lengths if dyadic(k))
        assert occupied == ([16] if sum(choices) == 1 else [])
        assert len(adj) == 23
        edges = sum(map(len, adj.values())) // 2
        assert edges == 27 - sum(choices)
        out[choices] = (edges, sorted(lengths))
    return out


def short_return_example():
    # Each variable step consists of a direct edge and a parallel path
    # with private internal vertices. The two fixed leads leave the
    # terminals bivalent after a disjoint long branch is added.
    serial = [{1}] + [{1, 2}] * 7 + [{1, 5}, {1, 4}, {1}]
    low = sum_prices(serial)
    assert low == set(range(11, 26))
    assert all(not dyadic(1 + max(m)) for m in serial if len(m) > 1)
    low_order = 1 + sum(map(max, serial))
    donor_order = low_order + 58 - 1
    assert (low_order, donor_order) == (26, 83)
    y = 65536
    assert y - 25 > 16 * donor_order * 25
    for high in (58, y):
        assert all(not dyadic(high + x) for x in low)
    assert all(not dyadic(x + 6) for x in low | {y})
    donor = low | {58}
    checks = 0
    for k in range(1, (low_order + y - 1) // (donor_order - 1) + 3):
        # j counts all internal and external paid joins.
        for j in range(k + 2):
            if k == 1:
                assert any(dyadic(x + 6 + j) for x in donor)
            else:
                lo, hi = 11 * k + 6 + j, 25 * k + 6 + j
                assert (1 << ((lo - 1).bit_length())) <= hi
            checks += 1
    return donor_order, y, checks


if __name__ == "__main__":
    assert __debug__
    print("missing-length lists", holes_test())
    print("sum, missing, balanced counts", menu_test())
    print("basis families and row tests", rank_test())
    print("donor inequalities", donor_test())
    print("physical graph controls (edge count, cycle lengths)", graph_example())
    print("short return (donor order, high price, failed joins)", short_return_example())
