"""Enumerate the physical cycles in the D=32 ordered bundle, without a pairing model."""

import collections
import json


def check(exponent=5):
    power = 1 << exponent
    rim = power + 4
    contacts = power // 2 - 4
    graph = [set() for _ in range(2 * rim)]

    def edge(u, v):
        assert u != v and v not in graph[u]
        graph[u].add(v)
        graph[v].add(u)

    for offset in (0, rim):
        for i in range(rim):
            edge(offset + i, offset + (i + 1) % rim)
    for i in range(contacts):
        a, parity = divmod(i, 2)
        edge(4 * a + parity, rim + 4 * a + 3 * parity)

    counts = collections.Counter()
    for root in range(2 * rim):
        def visit(path, used, spokes):
            last = path[-1]
            for nxt in graph[last]:
                across = (last < rim) != (nxt < rim)
                if nxt == root and len(path) >= 3 and path[1] < last:
                    counts[len(path), spokes + across] += 1
                if nxt > root and nxt not in used:
                    visit([*path, nxt], used | {nxt}, spokes + across)

        visit([root], {root}, 0)
    spectrum = sorted({k for k, _ in counts})
    assert all(k & (k - 1) for k in spectrum)
    for (k, r) in counts:
        if r >= 4:
            assert rim <= k <= rim + 2 * r
    return dict(order=len(graph), degrees=dict(collections.Counter(map(len, graph))),
                spectrum=spectrum, cycle_count=sum(counts.values()),
                length_and_spokes=[[k, r, counts[k, r]] for k, r in sorted(counts)])


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
