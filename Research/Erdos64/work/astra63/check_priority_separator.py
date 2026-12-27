"""Finite checks for ordered linkage, arbitrary ties and minimum separators.

Use all labelled simple graphs of orders 1 to 5. The first k vertices are
starts, with k ranging from 1 to n. Relabelling gives every nonempty source
set, including the cases when sources are also targets.
"""

from itertools import combinations


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def reached(adjacency, sources, removed):
    seen = sources & ~removed
    front = seen
    while front:
        neighbors = 0
        for v in vertices(front):
            neighbors |= adjacency[v]
        front = neighbors & ~(removed | seen)
        seen |= front
    return seen


def all_linkages(adjacency, sources, size):
    # For each target set B, store the union of all possible path supports
    # terminating at each individual target in a linkage to every site of B.
    supports = [[0] * size for _ in range(size)]

    def add(selected, occupied, paths):
        if not selected:
            table = supports[sum(paths)]
            for target, path in paths.items():
                table[target] |= path
            return
        a = selected & -selected
        others = selected ^ a
        add(others, occupied, paths)

        def extend(x, path):
            paths[x] = path
            add(others, occupied | path, paths)
            del paths[x]
            for nxt in vertices(adjacency[x] & ~(path | occupied | sources)):
                extend(nxt, path | nxt)
        extend(a, a)

    add(sources, 0, {})
    return supports


def test_graph(adjacency, sources, size):
    full = size - 1
    reach = [reached(adjacency, sources, z) for z in range(size)]
    supports = all_linkages(adjacency, sources, size)
    feasible = [b == 0 or any(table) for b, table in enumerate(supports)]
    cuts = []
    ranks = []
    pair_tests = 0
    for targets in range(size):
        separators = [z for z in range(size) if not reach[z] & targets]
        rank = min(z.bit_count() for z in separators)
        best = [z for z in separators if z.bit_count() == rank]
        cuts.append(best)
        ranks.append(rank)
        assert max((b & targets).bit_count() for b in range(size) if feasible[b]) == rank

        # All existing target-to-path incidences over all simultaneous
        # rank-optimal linkages are checked against every minimum cut.
        for b in range(size):
            if not feasible[b] or (b & targets).bit_count() != rank:
                continue
            for x in vertices(b & ~targets):
                union = supports[b][x]
                assert union
                for z in best:
                    assert not z & union
                    assert reach[z] & union == union
                    pair_tests += 1

    # All permutations and ties are covered by the prefix-extension test.
    # A feasible greedy basis must extend whenever its ground set gains rank.
    steps = 0
    for ground in range(size):
        for b in range(size):
            if b & ~ground or not feasible[b] or b.bit_count() != ranks[ground]:
                continue
            for x in vertices(full ^ ground):
                assert feasible[b | x] == (ranks[ground | x] > ranks[ground])
                steps += 1
    return steps, pair_tests


def run():
    cases = steps = comparisons = 0
    for n in range(1, 6):
        size = 1 << n
        pairs = list(combinations(vertices(size - 1), 2))
        for mask in range(1 << len(pairs)):
            adjacency = [0] * size
            for j, (a, b) in enumerate(pairs):
                if mask >> j & 1:
                    adjacency[a] |= b
                    adjacency[b] |= a
            for k in range(1, n + 1):
                s, p = test_graph(adjacency, (1 << k) - 1, size)
                steps += s
                comparisons += p
                cases += 1
    print("Graph and start-set representatives", cases)
    print("Greedy prefix extension tests", steps)
    print("All-minimum-cut support tests", comparisons)


if __name__ == "__main__":
    assert __debug__
    run()
