"""Verify two physical contractions followed by two protected-block increases."""

from hashlib import sha256


def edge(u, v):
    return (u, v) if u < v else (v, u)


def rail_edges(first, last):
    return {edge(u, u + 1) for u in range(first, last)}


def make_matching(n):
    pairs = {15: 4, 71: 270, 90: 20, 93: 62, 140: 110, 143: 152}
    for x, y in [(180, 80), (240, 200)]:
        for i, j in enumerate([1, 3, 0, 2]):
            pairs[x + i] = y + j
    unused_bottom = iter(sorted(set(range(n)) - set(pairs.values())))
    for x in range(n):
        if x not in pairs:
            pairs[x] = next(unused_bottom)
    assert sorted(pairs.values()) == list(range(n))
    return pairs


def trace(edges):
    adj = {}
    for u, v in edges:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    assert all(len(neighbors) == 2 for neighbors in adj.values())
    start = min(adj)
    cycle = [start]
    previous, current = start, min(adj[start])
    while current != start:
        cycle.append(current)
        u, v = adj[current]
        previous, current = current, (v if previous == u else u)
    assert len(edges) == len(cycle) == len(set(cycle))
    return cycle


def main():
    n = 320
    p = make_matching(n)
    rungs = {edge(x, n + y) for x, y in p.items()}
    graph = rail_edges(0, n - 1) | rail_edges(n, 2 * n - 1) | rungs
    edges = rail_edges(15, 71) | rail_edges(n + 4, n + 270)
    edges |= {edge(15, n + 4), edge(71, n + 270)}
    lengths = [len(trace(edges))]

    def detour(x1, x2):
        y1, y2 = sorted((p[x1], p[x2]))
        removed = rail_edges(n + y1, n + y2)
        fresh = rail_edges(x1, x2)
        fresh |= {edge(x, n + p[x]) for x in (x1, x2)}
        assert removed <= edges and not (edges & fresh)
        edges.difference_update(removed)
        edges.update(fresh)
        assert edges <= graph
        lengths.append(len(trace(edges)))

    detour(90, 93)
    detour(140, 143)
    for x, y in [(180, 80), (240, 200)]:
        assert rail_edges(n + y, n + y + 3) <= edges
        assert not (set(range(x, x + 4)) & set(trace(edges)))
        detour(x, x + 2)

    assert lengths == [324, 287, 250, 253, 256]
    digest = sha256(",".join(map(str, trace(edges))).encode()).hexdigest()
    print("simple cycle lengths", lengths)
    print("final ordered vertex-list SHA-256", digest)


if __name__ == "__main__":
    main()
