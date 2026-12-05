"""Enumerate four-foot bodies with three independent exterior arms.

Terminals 0,1 are the ends of the distinguished arm. The two source
terminals are 0,2 and the two sinks are 1,3. Terminal-terminal edges
are exterior and never included in a body. All edges here are physical.
"""

from collections import Counter
from itertools import combinations
from math import gcd


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def adjacency(n, edges):
    graph = [0] * n
    for a, b in edges:
        assert a != b
        graph[a] |= 1 << b
        graph[b] |= 1 << a
    return tuple(graph)


def edges_of(graph):
    return [(a, b) for a, row in enumerate(graph) for b in vertices(row) if a < b]


def connected(graph, allowed):
    if not allowed:
        return False
    reached = allowed & -allowed
    while True:
        more = reached
        for v in vertices(reached):
            more |= graph[v] & allowed
        if reached == more:
            return reached == allowed
        reached = more


def has_dyadic(graph):
    n = len(graph)
    for start in range(n):
        prefix = (1 << start) - 1

        def visit(v, used, size):
            if size >= 4 and size & (size - 1) == 0 and graph[v] & (1 << start):
                return True
            return any(visit(w, used | (1 << w), size + 1)
                       for w in vertices(graph[v] & ~(used | prefix)))

        if visit(start, 1 << start, 1):
            return True
    return False


def path_lengths(graph, a, b):
    lengths = set()
    forbidden = 15 ^ ((1 << a) | (1 << b))

    def visit(v, used, length):
        if v == b:
            lengths.add(length)
            return
        for w in vertices(graph[v] & ~(used | forbidden)):
            visit(w, used | (1 << w), length + 1)

    visit(a, 1 << a, 0)
    return sorted(lengths)


def body_status(graph):
    n = len(graph)
    full = (1 << n) - 1
    if any(not graph[v] for v in range(4)) or any(row.bit_count() < 3 for row in graph[4:]):
        return 'degrees'
    if not connected(graph, full ^ 15):
        return 'interior'
    cap = list(graph)
    for v in range(4):
        cap[v] |= 15 ^ (1 << v)
    if not all(connected(cap, full ^ (1 << a) ^ (1 << b))
               for a, b in combinations(range(n), 2)):
        return 'separator'
    if has_dyadic(graph):
        return 'dyadic'
    differences = 0
    for a, b in ((0, 1), (0, 3), (2, 1)):
        menu = path_lengths(graph, a, b)
        assert menu
        for length in menu:
            differences = gcd(differences, length - menu[0])
    return 'exchange' if differences in (1, 2) else 'retain'


def shared_head():
    for mask in range(4):
        first = [(0, 4), (1, 4)] + [(j + 2, 4) for j in range(2) if mask & (1 << j)]
        yield adjacency(5, first)
        yield adjacency(6, first + [(4, 5), (2, 5), (3, 5)])


def two_heads(child):
    tail_size = len(child) - 4 if child else 0
    positions = (4, 5, 2, 3)
    if child:
        remap = positions + tuple(range(6, 6 + tail_size))
        tail_edges = [(remap[a], remap[b]) for a, b in edges_of(child)]
    else:
        tail_edges = []
    options = ((4, 5), (4, 2), (4, 3), (5, 2), (5, 3))
    for mask in range(1 << len(options)):
        selected = [edge for i, edge in enumerate(options) if mask & (1 << i)]
        for branch in ((), *combinations(positions, 3)):
            independent_fourth = (4, 5) in selected or (4 in branch and 5 in branch)
            if independent_fourth and tail_size > 3:
                continue
            n = 6 + tail_size
            fringe = [(v, n) for v in branch]
            yield adjacency(n + bool(branch), [(0, 4), (1, 5)] + selected + tail_edges + fringe)


def enumerate_bodies(verbose=False):
    found = set()
    inputs = list(shared_head()) + list(two_heads(None))
    level = 0
    while inputs:
        level += 1
        outcomes = Counter()
        new = set()
        for graph in set(inputs):
            status = body_status(graph)
            outcomes[status] += 1
            if status == 'retain' and graph not in found:
                new.add(graph)
        if verbose:
            print('level', level, 'status', sorted(outcomes.items()),
                  'new interior orders', sorted(Counter(len(g)-4 for g in new).items()), flush=True)
        found.update(new)
        inputs = [g for child in new for g in two_heads(child)]
    return sorted(found, key=lambda g: (len(g), g))


if __name__ == '__main__':
    found = enumerate_bodies(True)
    print('total labelled bodies', len(found))
    for graph in found:
        print('body', edges_of(graph), 'three menus',
              [path_lengths(graph, *pair) for pair in ((0, 1), (0, 3), (2, 1))])
