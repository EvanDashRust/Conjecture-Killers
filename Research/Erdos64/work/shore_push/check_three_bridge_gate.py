"""Physical verification of the two C18 gates and their three bridges."""
from itertools import combinations, product
from collections import Counter


def gate_color(index):
    return {0: 0, 3: 1}.get(index % 6, 2)


def graph():
    neighbors = {v: set() for v in range(42)}

    def edge(a, b):
        assert a != b and b not in neighbors[a]
        neighbors[a].add(b)
        neighbors[b].add(a)

    for side in range(2):
        for i in range(18):
            edge(18 * side + i, 18 * side + (i + 1) % 18)
            edge(18 * side + i, 36 + 2 * gate_color(i) + side)
    for color in range(3):
        edge(36 + 2 * color, 37 + 2 * color)
    return neighbors


def connected(neighbors, removed):
    keep = set(neighbors) - set(removed)
    seen = {next(iter(keep))}
    queue = list(seen)
    while queue:
        for target in (neighbors[queue.pop()] & keep) - seen:
            seen.add(target)
            queue.append(target)
    return seen == keep


def arc(i, j, side, step):
    sites = [18 * side + i]
    while i != j:
        i = (i + step) % 18
        sites.append(18 * side + i)
    return sites


def check_cycle(neighbors, cycle):
    assert len(cycle) >= 3 and len(set(cycle)) == len(cycle)
    assert all(b in neighbors[a] for a, b in zip(cycle, cycle[1:] + cycle[:1]))


def main():
    neighbors = graph()
    assert all(connected(neighbors, cut) for cut in combinations(neighbors, 2))
    assert all(connected(neighbors, range(offset, offset + 18)) for offset in (0, 18))
    assert all(len(neighbors[v]) >= 3 for v in neighbors)
    sockets = [[i for i in range(18) if gate_color(i) == c] for c in (0, 1)]
    lengths = Counter()
    for a, b, d, c in product(sockets[0], sockets[1], sockets[1], sockets[0]):
        for direction_a, direction_b in product((-1, 1), repeat=2):
            cycle = arc(a, b, 0, direction_a) + [38, 39]
            cycle += arc(d, c, 1, direction_b) + [37, 36]
            check_cycle(neighbors, cycle)
            lengths[len(cycle)] += 1
    assert set(lengths) == {12, 18, 24, 30, 36}
    # The first octagon even survives deletion of every edge to the third bridge.
    for cycle in ([0, 1, 2, 3, 4, 5, 6, 36], [2, 3, 4, 40]):
        check_cycle(neighbors, cycle)
    assert sum(map(len, neighbors.values())) == 150
    print("42 vertices, 75 edges")
    print("two-vertex deletions checked:", len(neighbors) * (len(neighbors) - 1) // 2)
    print("prescribed two-bridge cycles by length:", sorted(lengths.items()))
    print("physical octagon:", (0, 1, 2, 3, 4, 5, 6, 36))
    print("physical square:", (2, 3, 4, 40))


if __name__ == "__main__":
    main()
