"""Replay the local perimeter exchange by constructing its physical cycles."""

from collections import Counter


def matchings(sites):
    if not sites:
        yield ()
        return
    first, *rest = sites
    yield from matchings(rest)
    for i, partner in enumerate(rest):
        unused = rest[:i] + rest[i + 1:]
        for m in matchings(unused):
            yield ((first, partner),) + m


def check(rims, bins):
    owner = {v: k for k, part in enumerate(bins) for v in part}
    inside = {frozenset((a, b)) for part in bins for a, b in zip(part, part[1:])}
    total = 0
    for matching in matchings(list(owner)):
        tips = {v for pair in matching for v in pair}
        counts = Counter(owner[v] for v in tips)
        if not tips or any(n % 2 for n in counts.values()):
            continue
        adjacency = {}
        transit_edges = set()

        def add(a, b):
            adjacency.setdefault(a, set()).add(b)
            adjacency.setdefault(b, set()).add(a)

        prices = 0
        for j, (a, b) in enumerate(matching):
            price = 5 + (2 * a + b) % 5
            prices += price
            path = [a, *[(j, k) for k in range(1, price)], b]
            for x, y in zip(path, path[1:]):
                add(x, y)
                transit_edges.add(frozenset((x, y)))

        old = lost = 0
        for rim in rims:
            marked = tips.intersection(rim)
            if not marked:
                continue
            old += len(rim)
            # Rotate to the first selected tip in any occupied oriented bin.
            part = bins[owner[next(iter(marked))]]
            start = next(v for v in part if v in marked)
            pivot = rim.index(start)
            path = rim[pivot:] + rim[:pivot] + [start]
            retain = True
            for a, b in zip(path, path[1:]):
                if a in marked:
                    retain = not retain
                if retain:
                    add(a, b)
                else:
                    assert frozenset((a, b)) in inside
                    lost += 1

        assert lost <= sum(len(bins[i]) - 1 for i in counts)
        assert all(len(neighbors) == 2 for neighbors in adjacency.values())
        unused = set(adjacency)
        new = 0
        while unused:
            start = next(iter(unused))
            prev, cur = None, start
            length = 0
            passed = False
            while cur in unused:
                unused.remove(cur)
                nxt = next(x for x in adjacency[cur] if x != prev)
                passed |= frozenset((cur, nxt)) in transit_edges
                prev, cur = cur, nxt
                length += 1
            assert cur == start and passed and length >= 5
            new += length
        assert new == old + prices - lost
        total += 1
    return total


if __name__ == "__main__":
    cases = [
        ([[0, 1, 2, 3, 4, 5, 6, 7]], [[7, 0, 1], [2, 3], [4, 5, 6]]),
        ([list(range(5)), list(range(5, 11))],
         [[4, 0], [2, 3], [10, 5, 6], [8, 9]]),
        ([list(range(4)), list(range(4, 8)), list(range(8, 12))],
         [[3, 0, 1], [6, 7, 4], [9, 10, 11]]),
        ([list(range(8))], [list(range(8))]),
    ]
    for rims, bins in cases:
        print("rim sizes", list(map(len, rims)), "bin sizes", list(map(len, bins)),
              "nonempty even matchings checked", check(rims, bins))

