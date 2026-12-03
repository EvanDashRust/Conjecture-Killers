"""Verify the serialized ring, extracting the two-terminal optimization from its literal edges."""
import json
from itertools import combinations, product
from pathlib import Path


def edge(v, w):
    return tuple(sorted((v, w)))


def port_cost(edges, x, y, parity):
    # Hold x at zero by complement symmetry, then eliminate all free bits.
    fixed = {x: 0, y: parity}
    factors = []
    for v, w in edges:
        scope = tuple(u for u in (v, w) if u not in fixed)
        values = {}
        for bits in product(range(2), repeat=len(scope)):
            coloring = fixed | dict(zip(scope, bits))
            values[bits] = int(coloring[v] == coloring[w])
        factors.append((scope, values))
    vertices = set(range(40)) - set(fixed)
    while vertices:
        neighbors = {v: set() for v in vertices}
        for scope, _ in factors:
            for v in scope:
                neighbors[v].update(scope)
        v = min(vertices, key=lambda u: (len(neighbors[u]), u))
        vertices.remove(v)
        active = [(s, f) for s, f in factors if v in s]
        factors = [(s, f) for s, f in factors if v not in s]
        remaining = tuple(sorted(neighbors[v] - {v}))
        values = {}
        for bits in product(range(2), repeat=len(remaining)):
            assignment = dict(zip(remaining, bits))
            scores = []
            for value in (0, 1):
                assignment[v] = value
                scores.append(sum(f[tuple(assignment[u] for u in s)] for s, f in active))
            values[bits] = min(scores)
        factors.append((remaining, values))
    return sum(f[()] for _, f in factors)


def cycle_spectra(cross, x, y):
    # Add xy. Connected 2-regular binary cycle-space elements using xy
    # give all simple crossing x--y paths, as well as cycles when xy is absent.
    edges = sorted(cross) + [edge(x, y)]
    tree = [[] for _ in range(40)]
    for index, (v, w) in enumerate(edges):
        tree[v].append((w, 1 << index))
        tree[w].append((v, 1 << index))
    root_paths = {x: 0}
    order = [x]
    for v in order:
        for w, bit in tree[v]:
            if w not in root_paths:
                root_paths[w] = root_paths[v] ^ bit
                order.append(w)
    assert len(order) == 40
    basis = [root_paths[v] ^ root_paths[w] ^ (1 << i) for i, (v, w) in enumerate(edges)]
    space = [0]
    for element in filter(None, basis):
        space.extend([s ^ element for s in space])
    paths, cycles = set(), set()
    for element in space[1:]:
        mask = element
        first_bit = mask & -mask
        start = edges[first_bit.bit_length() - 1][0]
        v = start
        while mask:
            for w, bit in tree[v]:
                if bit & mask:
                    break
            else:
                break
            mask ^= bit
            v = w
            if v == start:
                break
        # Even subgraphs in this subcubic graph are disjoint simple circuits.
        if mask == 0:
            if element >> (len(edges) - 1):
                paths.add(element.bit_count() - 1)
            else:
                cycles.add(element.bit_count())
    return paths, cycles


def main():
    data = json.loads(Path(__file__).with_name('bridge_ring_2730.json').read_text())
    n = data['ring']
    x, y = data['deleted_mate']
    first, second = data['colors'], data['alternative_optimal_colors']
    assert n == 130 and len(first) == len(second) == 2730
    assert set(first) == set(second) == {0, 1}
    edges = {edge(*e) for e in data['edges']}
    assert len(edges) == len(data['edges']) == 4095
    adj = [set() for _ in first]
    for v, w in edges:
        assert 0 <= v < w < len(first)
        adj[v].add(w)
        adj[w].add(v)
    assert all(len(s) == 3 for s in adj)
    for v, neighbors in enumerate(adj):
        for a, b in combinations(neighbors, 2):
            assert a not in adj[b] and adj[a] & adj[b] == {v}

    cap = {(v-n, w-n) for v, w in edges if n <= v < w < n+40}
    assert len(cap) == 59 and edge(x, y) not in cap
    cross = {(v, w) for v, w in cap if first[n+v] != first[n+w]}
    expected = {edge(v, (v+1) % n) for v in range(n)}
    designated = set()
    for i in range(n // 2):
        offset = n + 40*i
        expected.update((offset+v, offset+w) for v, w in cap)
        for col in (first, second):
            assert all((col[offset+v] != col[offset+w]) == ((v, w) in cross) for v, w in cap)
            assert col[2*i] != col[offset+x]
        join = (2*i+1, offset+y)
        expected.update([(2*i, offset+x), join])
        assert first[join[0]] == first[join[1]]
        designated.add(join)
    assert expected == edges
    assert {edge(*e) for e in data['designated_mates']} == designated
    assert len(data['designated_mates']) == len(designated) == 65

    costs = [port_cost(cap, x, y, parity) for parity in (0, 1)]
    costs_by_piece = []
    for u, v, a, b in product(range(2), repeat=4):
        costs_by_piece.append(costs[a ^ b] + (u == v) + (u == a) + (v == b))
    certified_min = min(costs_by_piece) * (n//2)
    mono = [{(v, w) for v, w in edges if col[v] == col[w]} for col in (first, second)]
    assert len(mono[0]) == len(mono[1]) == data['global_min_defects'] == certified_min == 650

    paths, cycles = cycle_spectra(cross, x, y)
    assert sorted(paths) == data['cap_port_paths']
    assert sorted(cycles | {n}) == data['crossing_lengths']
    assert {4, 6} <= paths and not any(z & (z-1) == 0 for z in cycles | {n})
    pair_lengths = {n+2+a+b for a in paths for b in paths}
    assert sorted(pair_lengths) == data['two_designated_mate_lengths']
    assert not any(z & (z-1) == 0 for z in pair_lengths)

    route = data['c256']
    assert len(set(route)) == len(route) == 256
    along = {edge(v, w) for v, w in zip(route, route[1:] + route[:1])}
    assert along <= edges
    actual_hits = along & mono[0]
    assert len(actual_hits) == 4 and actual_hits <= designated and not (along & mono[1])
    incoming = mono[1] - mono[0]
    outgoing = mono[0] - mono[1]
    assert outgoing == actual_hits
    assert incoming == {edge(v-1, v) for v, _ in outgoing}
    print('simple connected cubic graph, girth >= 5;', len(first), 'vertices,', len(edges), 'edges')
    print('minimum cap defects by port parity', costs, '; minimum piece', min(costs_by_piece))
    print('global optimum:', certified_min, 'defects and', len(edges)-certified_min, 'crossing edges')
    print('full reference crossing spectrum', sorted(cycles | {n}))
    print('all 2080 designated pairs: exactly', len(pair_lengths), 'lengths, from', min(pair_lengths), 'to', max(pair_lengths))
    print('simple C256 loses monochromatic edges', sorted(outgoing))
    print('new monochromatic edges in alternative optimum', sorted(incoming))


if __name__ == '__main__':
    main()
