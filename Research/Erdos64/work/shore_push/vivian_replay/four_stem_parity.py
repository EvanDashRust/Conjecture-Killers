"""Exact small controls for the four-stem even marked attachment."""

from collections import Counter


def connect(graph, u, v):
    graph.setdefault(u, set()).add(v)
    graph.setdefault(v, set()).add(u)


def path(graph, u, v, length, name):
    middle = [(name, i) for i in range(1, length)]
    nodes = [u, *middle, v]
    for left, right in zip(nodes, nodes[1:]):
        connect(graph, left, right)
    return nodes


def four_stem_graph(k):
    graph = {}
    z = [("z", i) for i in range(4)]
    h = [("h", i) for i in range(4)]
    for i in range(4):
        connect(graph, z[i], z[(i+1) % 4])
        path(graph, z[i], h[i], 2 if i % 2 == 0 else 1, ("stem", i))
        if i != 1:
            connect(graph, h[i], h[(i+1) % 4])
    # The inaccessible sector has odd baseline length 2k+1.
    current = h[1]
    bubbles = []
    for j in range(k):
        a, b = ("a", j), ("b", j)
        connect(graph, current, a)
        connect(graph, a, b)
        path(graph, a, b, 3, ("alt", j))
        bubbles.append(frozenset((a, b)))
        current = b
    connect(graph, current, h[2])
    return graph, frozenset(z[1:3]), frozenset((z[3], z[0])), bubbles


def cycles_through(graph, edge):
    start, end = tuple(edge)
    trail = [start]
    used = {start}

    def extend(v):
        if v == end:
            yield tuple(trail)
            return
        for w in graph[v] - used:
            if v == start and w == end:
                continue
            used.add(w)
            trail.append(w)
            yield from extend(w)
            trail.pop()
            used.remove(w)

    yield from extend(start)


def edges_of(cycle):
    return {frozenset((x, y)) for x, y in zip(cycle, cycle[1:] + cycle[:1])}


def main():
    for k in (1, 3, 8):
        graph, e, f, bubbles = four_stem_graph(k)
        hist = Counter()
        for cycle in cycles_through(graph, e):
            edges = edges_of(cycle)
            if f not in edges:
                continue
            visits_bubble = any(b.issubset(cycle) for b in bubbles)
            hist[len(cycle) % 2, visits_bubble] += 1
        assert hist[0, False] and hist[1, True] and not hist[0, True]
        print("four-stem", k, len(graph), sorted(hist.items()))
    for n in (4, 6, 8, 10):
        graph = {}
        for i in range(2*n):
            connect(graph, i, (i+1) % (2*n))
            connect(graph, i, (i+n) % (2*n))
        rungs = {frozenset((i, i+n)) for i in range(n)}
        hist = Counter((len(c) % 2, len(edges_of(c) & rungs))
                       for c in cycles_through(graph, frozenset((0, n))))
        assert all(r == 2 if parity == 0 else r % 2 == 1 for parity, r in hist)
        print("cubic Moebius", 2*n, sorted(hist.items()))


if __name__ == "__main__":
    main()
