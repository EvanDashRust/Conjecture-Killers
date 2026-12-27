"""Finite controls for unrestricted_anchor.md. Standard library, Python 3.10+.

For each deleted set S of order at most j, test all components of G-S.
This enumerates every connected target with at most j outside neighbors.
All graphs here are controls for the hitting lemma, irrespective of cycles.
"""
from itertools import combinations
from random import Random


def bits(mask):
    while mask:
        v = mask & -mask
        yield v
        mask ^= v


def edge_table(n, edges):
    adj = {1 << i: 0 for i in range(n)}
    for i, j in edges:
        assert 0 <= i < j < n
        adj[1 << i] |= 1 << j
        adj[1 << j] |= 1 << i
    return adj


def components(adj, live):
    # Independent of the spanning forest used for padding.
    while live:
        todo = live & -live
        comp = 0
        while todo:
            v = todo & -todo
            comp |= v
            todo = (todo | (adj[v] & live)) & ~comp
        yield comp
        live ^= comp


def pad(adj, live, j, numerator, denominator):
    # t=numerator/denominator throughout the recursion.
    if not j:
        result = 0
        for cc in components(adj, live):
            if cc.bit_count() * denominator >= numerator:
                result |= cc & -cc
        return result

    # Work bottom up in one fixed spanning forest.
    remaining = live
    order = []
    children = {}
    while remaining:
        start = remaining & -remaining
        remaining ^= start
        stack = [start]
        while stack:
            v = stack.pop()
            order.append(v)
            children[v] = adj[v] & remaining
            remaining ^= children[v]
            stack.extend(bits(children[v]))
    cuts = 0
    weight = {}
    for v in reversed(order):
        size = 1 + sum(weight[w] for w in bits(children[v]))
        if size * j * denominator >= numerator:
            weight[v] = 0
            cuts |= v
        else:
            weight[v] = size
    assert cuts.bit_count() * numerator <= j * denominator * live.bit_count()
    result = cuts
    for x in bits(cuts):
        result |= pad(adj, live ^ x, j - 1, numerator, denominator)
    return result


def check(adj, den):
    n = len(adj)
    full = (1 << n) - 1
    result = pad(adj, full, 2, n, den)
    assert result.bit_count() <= 2 * den * (1 + den * (1 + den))
    tests = 0
    for j in range(3):
        for sep in combinations(adj, j):
            for cc in components(adj, full ^ sum(sep)):
                if cc.bit_count() * den >= n:
                    assert cc & result
                    tests += 1
    return tests, result.bit_count()


def run():
    count = tests = 0
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for code in range(1 << len(pairs)):
            edges = (pairs[v.bit_length() - 1] for v in bits(code))
            hits, _ = check(edge_table(n, edges), 2)
            count += 1
            tests += hits
    print("all labelled graphs through order 6, t=n/2",
          "graphs", count, "target occurrences", tests)
    rand = Random(6401168)
    count = tests = max_size = 0
    for n in (25, 48, 65, 96):
        pairs = list(combinations(range(n), 2))
        for case in range(9):
            if case == 0:
                edges = [(0, i) for i in range(1, n)]
            elif case == 1:
                edges = [(i - 1, i) for i in range(1, n)] + [(0, n - 1)]
            elif case == 2:
                edges = [(rand.randrange(i), i) for i in range(1, n)]
            elif case == 3:
                edges = [(i - 1, i) for i in range(1, n)]
            else:
                edges = [e for e in pairs if rand.randrange(n) < case - 3]
            hits, size = check(edge_table(n, edges), 8)
            count += 1
            tests += hits
            max_size = max(size, max_size)
    print("stars, cycles, trees, paths and seeded samples, t=n/8",
          "graphs", count, "target occurrences", tests, "largest padding", max_size)
    print("padding checks passed")


if __name__ == "__main__":
    run()
