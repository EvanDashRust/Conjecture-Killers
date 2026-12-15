"""Verify physical alternating-arc repacking for all partial matchings on small rims."""
from collections import defaultdict
from itertools import combinations


def matchings(ports):
    if not ports:
        yield ()
        return
    head, *tail = ports
    yield from matchings(tail)
    for other in tail:
        for rest in matchings([v for v in tail if v != other]):
            yield ((head, other),) + rest


def replay(rims):
    membership = {v: i for i, rim in enumerate(rims) for v in rim}
    count = 0
    for matching in matchings(list(membership)):
        # Tiny independent oracle: choose the largest even subset, allowing loops.
        for loss in range(len(matching) + 1):
            found = False
            for subset in combinations(matching, len(matching) - loss):
                used = {v for pair in subset for v in pair}
                if all(sum(v in used for v in rim) % 2 == 0 for rim in rims):
                    found = True
                    break
            if found:
                break
        assert loss < len(rims)
        adjacency = defaultdict(set)

        def join(a, b):
            assert a != b and b not in adjacency[a]
            adjacency[a].add(b)
            adjacency[b].add(a)

        prices = []
        for j, (a, b) in enumerate(subset):
            price = 3 + (a + b) % 4
            vertices = [a, *((j, t) for t in range(price - 1)), b]
            for x, y in zip(vertices, vertices[1:]):
                join(x, y)
            prices.append(price)
        kept = 0
        touched = 0
        for rim in rims:
            ports = [i for i, v in enumerate(rim) if v in used]
            if not ports:
                continue
            touched += len(rim)
            arcs = [[], []]
            for j, a in enumerate(ports):
                b = ports[(j + 1) % len(ports)]
                for k in range((b - a) % len(rim)):
                    pos = (a + k) % len(rim)
                    arcs[j % 2].append((rim[pos], rim[(pos + 1) % len(rim)]))
            chosen = max(arcs, key=len)
            for x, y in chosen:
                join(x, y)
            kept += len(chosen)
        assert all(len(neighbors) == 2 for neighbors in adjacency.values())
        assert 2 * kept >= touched
        # Check every reconstructed component contains an entire selected return.
        remaining = set(adjacency)
        while remaining:
            current = start = next(iter(remaining))
            cycle = []
            previous = None
            while current in remaining:
                remaining.remove(current)
                cycle.append(current)
                neighbor = next(v for v in adjacency[current] if v != previous)
                previous, current = current, neighbor
            assert current == start and len(cycle) >= 3
            assert any(isinstance(v, tuple) for v in cycle)
        assert len(adjacency) == sum(prices) + kept
        count += 1
    return count


if __name__ == "__main__":
    for lengths in ((6,), (3, 3), (3, 4), (3, 3, 3)):
        rims = []
        pos = 0
        for length in lengths:
            rims.append(list(range(pos, pos + length)))
            pos += length
        print(f"rim lengths {lengths}, matchings {replay(rims)}")
