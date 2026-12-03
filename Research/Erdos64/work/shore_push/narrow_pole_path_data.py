"""Direct checks of the subdivided narrow two-terminal path-data model."""

from collections import defaultdict
from itertools import combinations


def check(d):
    assert d >= 32 and d & (d - 1) == 0
    adj = defaultdict(list)
    edges = []

    def link(a, b, length):
        index = len(edges)
        edges.append((a, b, length))
        adj[a].append((b, length, index))
        adj[b].append((a, length, index))
        return index

    terminal_edges = []
    for root, center, prefix, branch in [('s', 'u', 'a', 'p'), ('t', 'v', 'b', 'q')]:
        first = link(root, prefix + '0', 1)
        second = link(root, prefix + '1', 1)
        terminal_edges.append({first, second})
        link(prefix + '0', branch, 1)
        link(branch, center, 4)
        link(prefix + '0', center, 5)
        link(prefix + '1', center, 5)
        link(prefix + '1', center, 5)
    for length in (d - 12, d - 11, d - 10, 2*d - 13, 2*d - 12):
        for _ in range(3):
            link('u', 'v', length)
    link('p', 'q', d + 5)

    paths = []
    cycles = set()
    for root in adj:
        seen = {root}

        def visit(v, ids, length):
            if root == 's' and v == 't':
                paths.append((length, ids))
            for w, weight, i in adj[v]:
                if w == root and ids and i > ids[0]:
                    cycles.add(length + weight)
                elif w not in seen:
                    seen.add(w)
                    visit(w, ids + (i,), length + weight)
                    seen.remove(w)

        visit(root, (), 0)

    assert all(length & (length - 1) for length in cycles)
    required = {d, d + 1, d + 2, 2*d - 1, 2*d}
    all_lengths = {l for l, _ in paths}
    assert min(all_lengths) == d and max(all_lengths) == 2*d
    for a in terminal_edges[0]:
        for b in terminal_edges[1]:
            assert required <= {l for l, ids in paths if ids[0] == a and ids[-1] == b}
    for failed in combinations(range(len(edges)), 2):
        removed = set(failed)
        if removed in terminal_edges:
            continue
        assert required <= {l for l, ids in paths if removed.isdisjoint(ids)}
    print(d, "terminal spectrum", sorted(all_lengths),
          "cycle lengths", sorted(cycles), "terminal paths", len(paths))


if __name__ == '__main__':
    for distance in (32, 64, 128):
        check(distance)
