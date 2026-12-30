"""Replay local graph calculations in adjacency_barrier.md. Python 3.10+."""

from collections import Counter
from itertools import combinations
from math import comb

CYCLE = [(4 + i, 4 + (i + 1) % 7) for i in range(7)]
PAIRS = [(0, 10), (0, 1), (1, 9), (1, 4), (2, 8), (2, 6), (2, 3), (3, 7), (3, 5)]
ROW_EDGES = PAIRS + [(4 + i, 4 + (i + 2) % 7) for i in range(7)]
EDGES = CYCLE + [(a, 11 + i) for i, p in enumerate(PAIRS) for a in p]
TERMINALS = set(range(11, 20)) | {0}


def graph():
    adj = [set() for _ in range(20)]
    for u, v in EDGES:
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    assert all(len(links) == 3 - int(v in TERMINALS) for v, links in enumerate(adj))
    return adj


def cycles(adj):
    for i in range(len(adj)):
        todo = [(i,)]
        while todo:
            p = todo.pop()
            if len(p) >= 3 and p[1] < p[-1] and i in adj[p[-1]]:
                yield p
            for w in adj[p[-1]]:
                if w > i and w not in p:
                    todo.append(p + (w,))


def geometry(adj):
    all_cycles = list(cycles(adj))
    counts = Counter(map(len, all_cycles))
    assert len(all_cycles) == 42
    assert sorted(counts) == [6, 7, 9, 10, 11, 12, 13, 14, 15, 17, 18]
    assert all(any(v in c for c in all_cycles) for v in range(11, 20))
    print("simple cycle counts", sorted(counts.items()))
    tested = 0
    for k in range(3):
        for cut in combinations(range(len(adj)), k):
            free = set(range(len(adj))) - set(cut)
            while free:
                block = [free.pop()]
                for v in block:
                    for w in adj[v].intersection(free):
                        free.remove(w)
                        block.append(w)
                assert len(set(block) & TERMINALS) >= 3 - k
            tested += 1
    print("deletion sets with terminal checks", tested)


def row_cuts():
    small = []
    for x in range(1 << 11):
        size = sum(((x >> a) ^ (x >> b)) & 1 for a, b in ROW_EDGES)
        if size <= 2:
            small.append((x, size))
    assert small == [(0, 0), (1, 2), (2046, 2), (2047, 0)]
    print("two-step projection shores by mask, cut size", small)


def leaf_table(adj):
    # Directly test every independent assignment of the 20 vertex bits.
    weights = Counter()
    tiny = []
    checked = 0

    def process(i, selected):
        nonlocal checked
        if i == 20:
            checked += 1
            hit = [len(ns & selected) % 2 for ns in adj]
            if any(hit[:11]):
                return
            plus = sum(t in selected for t in range(11, 20))
            minus = sum(hit[11:])
            weights[plus + minus] += 1
            if plus + minus <= 2:
                tiny.append(sorted(selected))
            return
        process(i + 1, selected)
        if not (selected & adj[i]):
            process(i + 1, selected | {i})

    process(0, set())
    assert tiny == [[], [0]]
    coeff = [weights[i] for i in range(10)]
    assert coeff == [1, 0, 1, 8, 5, 11, 27, 17, 4, 4]
    print("independent assignments", checked)
    print("leaf polynomial", coeff)
    print("light states", tiny)
    return coeff


def polynomial(f):
    square = [
        sum(x * y for i, x in enumerate(f) for j, y in enumerate(f) if i + j == k)
        for k in range(19)
    ]
    upper = [0] * 19
    for i in range(10):
        upper[2 * i] = comb(9, i) * (2**i)
        if i:
            upper[2 * i] -= comb(8, i - 1) * 2 ** (i - 1)
    d = [0, 0] + [a - b for a, b in zip(upper, square)] + [0, 0]
    result = [d[j] + 2 * d[j + 1] + d[j + 2] for j in range(21)]
    assert min(result) >= 0
    print("scaled upper minus square", result)


if __name__ == "__main__":
    g = graph()
    geometry(g)
    row_cuts()
    polynomial(leaf_table(g))
