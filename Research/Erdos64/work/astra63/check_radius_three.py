"""Independent replay of a vertex-selection strategy. Standard Python 3.10+."""
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")
alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
picks = iter(alphabet.index(c) for row in
             Path(__file__).with_name("radius_three.trace").read_text().split()
             for c in row)
stats, chosen, kills = Counter(), Counter(), Counter()


def cycle_length(G, source, target):
    """Test the sole closing edge via disjoint half paths in the old graph."""
    if not G[source] or not G[target]:
        return 0
    # For L in {4,8,16}, seek internally disjoint walks of lengths
    # L/2-1 and L/2 from the two ends, meeting at their last vertex.
    def halves(start, excluded, length):
        frontier = [(start, (1 << start) | (1 << excluded))]
        for _ in range(length):
            frontier = [(w, used | (1 << w)) for v, used in frontier for w in G[v]
                        if not used >> w & 1]
        return frontier

    for k in (2, 4, 8):
        if len(G) < 2*k:
            break
        table = {}
        for v, mask in halves(source, target, k-1):
            inner = mask - (1 << source) - (1 << target) - (1 << v)
            table.setdefault(v, []).append(inner)
        if not table:
            break
        for v, mask in halves(target, source, k):
            if v in table and any(mask & t == 0 for t in table[v]):
                return 2*k
    return 0


def possibilities(color, G, x):
    """Each item describes new colors, then the edges to install in order."""
    n = len(color)
    s = color[x]
    needed = s-1 not in {color[u] for u in G[x]}
    assert needed or len(G[x]) < 3
    if needed:
        assert s == 3
    allowed = {s-1} if needed else {s-1, s, s+1} & {1, 2, 3}
    if s == 2:
        allowed.discard(1)  # an old 2 has exactly one parent
    for y, c in enumerate(color):
        if y != x and c in allowed and y not in G[x]:
            if c == 2 and s == 1:
                continue  # an old 2 has exactly one parent
            yield (), ((x, y),)
    for c in sorted(allowed):
        if c == 1:
            yield (1,), ((n, 0), (n, x))
        elif c == 2 and s != 1:
            for y, t in enumerate(color):
                if t == 1:
                    yield (2,), ((n, y), (n, x))
            yield (2, 1), ((0, n+1), (n+1, n), (n, x))
        else:
            yield (c,), ((n, x),)


def verify(color, G, depth):
    x = next(picks)
    assert 0 < x < len(G) == len(color)
    assert color[0] == 0
    stats['depth'] = max(stats['depth'], depth)
    stats['sites'] = max(stats['sites'], len(G))
    stats['states'] += 1
    chosen[color[x]] += 1
    live = 0
    for new, edges in possibilities(color, G, x):
        J = G + ((),) * len(new)
        for i, (a, b) in enumerate(edges):
            assert a != b and b not in J[a]
            if i+1 == len(edges):
                cycle = cycle_length(J, a, b)
                if cycle:
                    kills[cycle] += 1
                    break
            else:
                assert not J[a] or not J[b]
            adj = list(J)
            adj[a] += (b,)
            adj[b] += (a,)
            J = tuple(adj)
        else:
            live += 1
            verify(color+new, J, depth+1)
    if not live:
        stats['leaves'] += 1


if __name__ == '__main__':
    verify((0, 1), ((1,), (0,)), 0)
    assert next(picks, None) is None
    print('verified full decision tree')
    print('tree', dict(sorted(stats.items())))
    print('selected levels', dict(sorted(chosen.items())))
    print('closed branches by shortest closing cycle', dict(sorted(kills.items())))
