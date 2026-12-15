"""Exact physical check for the repeated-attachment core at a marked pentagon edge."""

from collections import Counter
from itertools import combinations


def make_core(left, right, separation):
    adj = [set() for _ in range(16)]

    def edge(u, v):
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)

    # The marked edge 0--4 has actually been deleted.
    for i in range(4):
        edge(i, i + 1)
    for i in range(5):
        edge(5 + i, 5 + (i + 1) % 5)
    for i, pair in enumerate((left, right)):
        start = 10 + 3 * i
        for x, y in combinations(range(start, start + 3), 2):
            edge(x, y)
        edge(pair[0], start)
        edge(pair[1], start + 1)
        edge(5 + i * separation, start + 2)
    return adj


def all_paths(adj, s, t):
    active = [(s, (s,))]
    while active:
        u, path = active.pop()
        if u == t:
            yield path
        else:
            active.extend((v, path + (v,)) for v in adj[u] if v not in path)


def cycle_lengths(adj):
    lengths = set()
    for root in range(len(adj)):
        for neighbor in adj[root]:
            for path in all_paths(adj, neighbor, root):
                if len(path) > 2 and min(path) == root:
                    lengths.add(len(path))
    return lengths


def check():
    pairs = list(combinations(range(5), 2))
    by_power = Counter()
    survivors = []
    for left, right in combinations(pairs, 2):
        if set(left) & set(right):
            continue
        for separation in (1, 2):
            adj = make_core(left, right, separation)
            powers = tuple(sorted(cycle_lengths(adj) & {4, 8, 16}))
            by_power[powers] += 1
            if powers:
                continue
            root = next(i for i in range(5) if i not in left and i not in right)
            ports = [root, *(5 + i for i in range(5) if i not in (0, separation))]
            for a, b in combinations(ports, 2):
                costs = {len(p)-1 for p in all_paths(adj, a, b)}
                assert {12, 13} <= costs
                if a == root:
                    assert costs == set(range(5, 15))
            survivors.append((left, right, separation, root, ports[1:]))
    assert sum(by_power.values()) == 30 and len(survivors) == 2
    print('30 physical layouts, sets of dyadic cycle lengths:', sorted(by_power.items()))
    print('survivors: (left, right, W separation, start socket, W sockets):', survivors)
    print('all survivor port pairs admit 12,13; every start-to-W menu is exactly [5,14]')


def arbitrary_double_families():
    # Each of the two used triangle corners reaches a nonempty subset of the
    # five marked-path sites. Within one footprint distance 2 is forbidden;
    # across corners every distance must be 2 or 3.
    sites = range(5)
    groups = [s for k in range(1, 6) for s in combinations(sites, k)
              if all(abs(a-b) != 2 for a, b in combinations(s, 2))]
    types = [(x, y) for x, y in combinations(groups, 2)
             if all(abs(a-b) in (2, 3) for a in x for b in y)]
    assert len(types) == 10
    outcomes = Counter()
    for size in range(6):
        for family in combinations(types, size):
            diagonals = [{tuple(sorted((a, b))) for a in x for b in y} for x, y in family]
            if any(p & q for p, q in combinations(diagonals, 2)):
                continue
            adj = [set() for _ in range(5 + 3 * size)]

            def edge(a, b):
                adj[a].add(b)
                adj[b].add(a)

            for i in range(4):
                edge(i, i+1)
            for i, (x, y) in enumerate(family):
                start = 5 + 3 * i
                for u, v in combinations(range(start, start + 3), 2):
                    edge(u, v)
                for site in x:
                    edge(site, start)
                for site in y:
                    edge(site, start+1)
            if cycle_lengths(adj) & {4, 8, 16}:
                continue
            uncovered = {1, 2, 3} - {u for x, y in family for u in x+y}
            assert uncovered
            outcomes[size] += 1
    print('admissible marked-path double types:', len(types))
    print('dyadic-free double families by cardinality; every one leaves a free interior site:', sorted(outcomes.items()))
    assert outcomes == {0: 1, 1: 10, 2: 5}


if __name__ == '__main__':
    check()
    arbitrary_double_families()
