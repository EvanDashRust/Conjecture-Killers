"""Check two fixed pentagon/triangle hosts and every subset of their triangle labels."""

from collections import Counter
from itertools import combinations


REPEATED = [
    (0, 5, 0, 9, 14), (1, 13, 1, 11, 4), (2, 8, 2, 9, 6),
    (3, 1, 3, 12, 13), (4, 13, 4, 2, 10), (5, 7, 5, 11, 9),
    (6, 3, 6, 10, 12), (7, 11, 7, 14, 10), (8, 0, 8, 14, 12),
]
DISTINCT = [
    (7, 9, 14, 3, 4), (8, 3, 5, 10, 6), (1, 12, 11, 2, 13),
    (4, 9, 0, 7, 14), (6, 1, 8, 2, 5), (11, 7, 6, 14, 5),
    (10, 3, 2, 1, 0), (11, 0, 13, 12, 10), (4, 8, 13, 9, 12),
]


def physical(rows):
    sites = 5 * len(rows)
    labels = sites // 3
    adj = [set() for _ in range(2 * sites)]

    def edge(u, v):
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)

    used = [0] * labels
    for i, row in enumerate(rows):
        for j, label in enumerate(row):
            socket = 5 * i + j
            edge(socket, 5 * i + (j + 1) % 5)
            edge(socket, sites + 3 * label + used[label])
            used[label] += 1
    assert set(used) == {3}
    for label in range(labels):
        start = sites + 3 * label
        for u, v in combinations(range(start, start + 3), 2):
            edge(u, v)
    assert set(map(len, adj)) == {3}
    return adj


def simple_cycle(adj, order):
    for root in range(len(adj)):
        active = [(root, (root,))]
        while active:
            v, path = active.pop()
            if len(path) == order:
                if root in adj[v]:
                    assert len(set(path)) == order
                    return path
            else:
                active.extend((w, path + (w,)) for w in adj[v] if w > root and w not in path)
    return None


def all_pair_deletions(adj):
    vertices = set(range(len(adj)))
    tested = 0
    for pair in combinations(vertices, 2):
        targets = vertices - set(pair)
        seen = {min(targets)}
        active = list(seen)
        while active:
            added = (adj[active.pop()] & targets) - seen
            seen.update(added)
            active.extend(added)
        assert seen == targets
        tested += 1
    return tested


def missing_sockets(bits):
    available = {i for i in range(5) if bits & (1 << i)}
    pairs = [(i, (i + 1) % 5) for i in sorted(available) if (i + 1) % 5 in available]
    best = 0
    for n in (1, 2):
        for choice in combinations(pairs, n):
            if len({v for edge in choice for v in edge}) == 2 * n:
                best = n
    return len(available) - 2 * best


def verify(name, rows):
    adj = physical(rows)
    print(name, 'order', len(adj), 'connected under every two-site deletion:', all_pair_deletions(adj))
    for h in (4, 8, 16, 32):
        cycle = simple_cycle(adj, h)
        print('cycle', h, cycle)
        if h <= 8:
            assert cycle is None
        if h == 16:
            assert cycle is not None
    deficits = [missing_sockets(bits) for bits in range(32)]
    histogram = Counter()
    for chosen in range(1, 1 << 15):
        d = sum(deficits[sum(((chosen >> label) & 1) << i for i, label in enumerate(row))]
                for row in rows)
        histogram[d] += 1
    print('unmatched sockets over every nonempty triangle-label subset:', sorted(histogram.items()))
    assert sum(histogram.values()) == 2 ** 15 - 1 and min(histogram) == 2


if __name__ == '__main__':
    verify('one repeated label in each pentagon', REPEATED)
    assert all(len(set(row)) == 5 for row in DISTINCT)
    verify('five distinct labels in each pentagon', DISTINCT)
