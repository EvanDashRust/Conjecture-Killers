"""Exhaustive check of the three-arm instance in fusion_rows.md."""
from itertools import combinations


def graph():
    adj = [set() for _ in range(22)]
    edges = [
        (0, 1), (0, 17), (1, 2), (1, 14), (2, 3), (2, 6),
        (3, 4), (4, 5), (4, 17), (5, 6), (6, 12), (6, 16),
        (9, 10), (9, 15), (10, 11), (10, 16), (11, 12),
        (11, 14), (12, 13), (13, 15), (13, 17),
    ]
    for i, j in [(7, 8), (18, 19), (20, 21)]:
        edges.extend([(6, i), (i, j), (j, 9)])
    for i, j in edges:
        assert i != j and j not in adj[i]
        adj[i].add(j)
        adj[j].add(i)
    return adj


def paths(adj, s, t, trail=()):
    trail += (s,)
    if s == t:
        yield trail
        return
    for v in adj[s]:
        if v not in trail:
            yield from paths(adj, v, t, trail)


def check_rows(adj, first):
    vertices = range(first, len(adj))
    cycles = set()
    for deleted in vertices:
        comp = {next(v for v in vertices if v != deleted)}
        while True:
            new = set.union(*(adj[v] for v in comp)) - comp - {deleted}
            if not new:
                break
            comp.update(new)
        assert comp == set(vertices) - {deleted}
    for i, j in combinations(vertices, 2):
        lengths = {len(p)-1 for p in paths(adj, i, j)}
        if i in adj[j]:
            cycles.update(k+1 for k in lengths if k > 1)
        else:
            assert 7 in lengths
        if not adj[i] & adj[j] or {i, j} & {0, 1, 17}:
            assert 8 in lengths
    assert cycles == {5, 6, 7, 9, 10, 11, 12, 13, 14, 15}
    print('B' if first else 'H', 'cycle lengths', sorted(cycles))


def main():
    adj = graph()
    assert {i for i, a in enumerate(adj) if len(a) >= 4} == {6, 9}
    assert not adj[6] & adj[9] and 9 not in adj[6]
    assert len(adj[1]) == len(adj[17]) == 3
    check_rows(adj, 0)
    for j in adj[0]:
        adj[j].remove(0)
    adj[0] = set()
    check_rows(adj, 1)
    lengths = sorted({len(p)-1 for p in paths(adj, 1, 17)})
    assert lengths == [4, 5, 7, 8, 9, 10, 11, 12, 13]
    print('terminal lengths', lengths)
    for v in range(2, len(adj)):
        if v == 17 or {1, 17} & adj[v]:
            continue
        first, second = [[p for p in paths(adj, s, v) if len(p) == 8] for s in (1, 17)]
        pairs = [(x, y) for x in first for y in second if x[-2] != y[-2]]
        assert pairs and all(set(x[:-1]) & set(y[:-1]) for x, y in pairs)
        if v in (10, 12):
            assert len(adj[v]) == 3
            overlaps = [set(x[:-1]) & set(y[:-1]) for x, y in pairs
                        if 17 not in x and 1 not in y]
            assert any(not a & b for a, b in combinations(overlaps, 2))
        print('end', v, 'matched pairs', len(pairs))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    main()
