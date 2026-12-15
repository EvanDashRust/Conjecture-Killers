"""Check real-interval routing against explicit undirected unit-edge graphs."""
from itertools import combinations


def minimum_cover(intervals):
    selected = []
    unused = list(intervals)
    while unused:
        left = min(a for a, _ in unused)
        end = left
        while True:
            options = [(a, b) for a, b in unused if a <= end < b]
            if not options:
                break
            ear = max(options, key=lambda pair: (pair[1], -pair[0]))
            selected.append(ear)
            end = ear[1]
            unused = [(a, b) for a, b in unused if b > end]
    return selected


def replay(last, intervals):
    edges = {frozenset((j, j + 1)) for j in range(last)}
    paths = {}
    for a, b in intervals:
        # These test ears have bivalent interiors; only the routing is tested.
        route = [a, *((a, b, j) for j in range(2 * (b - a))), b]
        paths[a, b] = route
        edges.update(frozenset(pair) for pair in zip(route, route[1:]))
    chain = minimum_cover(intervals)
    sites = {j for a, b in intervals for j in range(a, b + 1)}
    choices = 0
    for count in range(len(chain) + 1):
        for active in combinations(chain, count):
            walk = [0]
            stop = 0
            for a, b in active:
                direction = 1 if a >= stop else -1
                walk.extend(range(stop + direction, a + direction, direction))
                walk.extend(paths[a, b][1:])
                stop = b
            walk.extend(range(stop + 1, last + 1))
            assert walk[0] == 0 and walk[-1] == last and len(set(walk)) == len(walk)
            assert all(frozenset(pair) in edges for pair in zip(walk, walk[1:]))
            length = len(walk) - 1
            gain = sum(len(paths[a, b]) - 1 - (b - a) for a, b in active)
            overlaps = sum(max(0, b - c) for (_, b), (c, _) in zip(active, active[1:]))
            assert length == last + gain + 2 * overlaps
            if count == len(chain):
                assert length >= last + len(sites)
            choices += 1
    return choices


if __name__ == "__main__":
    for last in range(1, 6):
        pairs = list(combinations(range(last + 1), 2))
        families = choices = 0
        for count in range(len(pairs) + 1):
            for family in combinations(pairs, count):
                choices += replay(last, family)
                families += 1
        print(f"sites={last + 1} interval_families={families} physical_routes={choices}")
