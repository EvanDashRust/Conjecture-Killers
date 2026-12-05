"""Check the finite C9 control on a K4 base with the archived fifteen-site donor."""

from collections import Counter
from itertools import combinations
from pathlib import Path


def graph6_edges(path):
    data = path.read_bytes().strip()
    n = data[0] - 63
    assert 0 < n < 63
    bits = [((char - 63) >> shift) & 1 for char in data[1:] for shift in range(5, -1, -1)]
    pairs = [(i, j) for j in range(n) for i in range(j)]
    return n, {pair for pair, bit in zip(pairs, bits, strict=False) if bit}


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    return adj


def check_three_connected(adj):
    for u, v in combinations(range(len(adj)), 2):
        first = next(x for x in range(len(adj)) if x not in (u, v))
        seen = {first, u, v}
        stack = [first]
        while stack:
            for w in adj[stack.pop()] - seen:
                seen.add(w)
                stack.append(w)
        assert len(seen) == len(adj), (u, v)


def edge_blocks(adj):
    """Tarjan edge stack, including bridges as single-edge blocks."""
    time = 0
    discovery = [-1] * len(adj)
    stack = []
    blocks = []

    def visit(v, parent):
        nonlocal time
        discovery[v] = time
        time += 1
        low = discovery[v]
        for w in adj[v]:
            if w == parent:
                continue
            if discovery[w] == -1:
                pos = len(stack)
                stack.append((v, w))
                child = visit(w, v)
                if child >= discovery[v]:
                    blocks.append(stack[pos:])
                    del stack[pos:]
                low = min(low, child)
            elif discovery[w] < discovery[v]:
                stack.append((v, w))
                low = min(low, discovery[w])
        return low

    visit(0, -1)
    assert all(t >= 0 for t in discovery) and not stack
    return blocks


def simple_cycle_lengths(adj):
    lengths = Counter()
    for block in edge_blocks(adj):
        if len(block) == 1:
            continue
        g = {}
        for v, w in block:
            g.setdefault(v, set()).add(w)
            g.setdefault(w, set()).add(v)
        for first in g:
            def walk(v, second, used):
                for w in g[v]:
                    if w == first and v > second:
                        lengths[len(used)] += 1
                    elif w > first and w not in used:
                        walk(w, second, used | {w})

            for second in g[first]:
                if second > first:
                    walk(second, second, {first, second})
    return lengths


def first_short_host_dyadic(adj):
    for length in (4, 8, 16):
        for first in range(len(adj)):
            def walk(path):
                if len(path) == length:
                    return path if first in adj[path[-1]] else None
                for w in sorted(adj[path[-1]]):
                    if w > first and w not in path:
                        answer = walk(path + [w])
                        if answer:
                            return answer
                return None

            cycle = walk([first])
            if cycle:
                return cycle
    raise AssertionError('expected a short dyadic in the full host')


def run():
    path = Path(__file__).resolve().parents[1] / 'reviewer' / 'three_poles_15.g6'
    m, donor_edges = graph6_edges(path)
    d = adjacency(m, donor_edges)
    ports = [v for v in range(m) if len(d[v]) == 2]
    assert len(ports) == 3 and all(len(nbrs) in (2, 3) for nbrs in d)
    check_three_connected(adjacency(m + 1, donor_edges | {(p, m) for p in ports}))
    packet = 12 + 2 * m
    original = set()
    deleted = set()

    def add(i, j, cut=False):
        e = tuple(sorted((i, j)))
        assert e not in original and i != j
        original.add(e)
        if cut:
            deleted.add(e)

    for v in range(4):
        start = packet * v
        for i in range(9):
            add(start + i, start + (i + 1) % 9)
        for copy in range(2):
            offset = start + 9 + copy * m
            for i, j in donor_edges:
                add(offset + i, offset + j)
            for k, p in enumerate(ports):
                add(offset + p, start + 3 * k + copy + 1, cut=k > 0)

    corridors = []
    for u, v in combinations(range(4), 2):
        sites = []
        for x, y in ((u, v), (v, u)):
            index = [z for z in range(4) if x != z].index(y)
            turn = packet * x + 9 + 2 * m + index
            add(packet * x + 3 * index, turn)
            sites.append(turn)
        add(*sites)
        corridors.append(sites)
    for i, (left, _) in enumerate(corridors):
        add(left, corridors[(i + 1) % len(corridors)][1], cut=True)

    n = 4 * packet
    full = adjacency(n, original)
    pruned = adjacency(n, original - deleted)
    assert all(len(row) == 3 for row in full)
    check_three_connected(full)
    witness = first_short_host_dyadic(full)
    lengths = simple_cycle_lengths(pruned)
    assert all(k >= 3 and k & (k - 1) for k in lengths)
    assert sum(3 - len(row) for row in pruned) == 44
    print('vertices', n, 'host_edges', len(original), 'host_three_connected', True)
    print('full host dyadic', witness)
    print('pruned_edges', len(original - deleted), 'lost_incidences', 2 * len(deleted),
          'hidden_vertices', 8 * m, 'minimum_degree', min(map(len, pruned)))
    print('all simple cycles by length:', dict(sorted(lengths.items())))


if __name__ == '__main__':
    run()
