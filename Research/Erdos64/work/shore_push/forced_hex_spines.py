"""Calibrate the forced hexagonal-torus spines and trace an actual 2,048-cycle."""

from collections import Counter, deque
from hashlib import sha256
import json
from pathlib import Path
import sys


def edge(x, y):
    assert x != y
    return tuple(sorted((x, y)))


def neighbors(n, edges):
    graph = [set() for _ in range(n)]
    for x, y in edges:
        graph[x].add(y)
        graph[y].add(x)
    return graph


def simple_paths(graph, source, target):
    def visit(path, used):
        current = path[-1]
        if current == target:
            yield tuple(path)
            return
        for vertex in sorted(graph[current] - used):
            yield from visit(path + [vertex], used | {vertex})
    yield from visit([source], {source})


def girth(graph):
    best = len(graph) + 1
    for root in range(len(graph)):
        distance = {root: 0}
        parent = {root: -1}
        queue = deque([root])
        while queue:
            x = queue.popleft()
            if 2 * distance[x] > best:
                continue
            for y in graph[x]:
                if y not in distance:
                    parent[y] = x
                    distance[y] = distance[x] + 1
                    queue.append(y)
                elif parent[x] != y and parent[y] != x:
                    best = min(best, distance[x] + distance[y] + 1)
    return best


def calibrate():
    hamilton = {edge(i, (i + 1) % 14) for i in range(14)}
    heawood = hamilton | {edge(i, (i + 5) % 14) for i in range(0, 14, 2)}
    assert girth(neighbors(14, heawood)) == 6
    two = heawood - {edge(0, 1)}
    menu = {}
    for path in simple_paths(neighbors(14, two), 0, 1):
        menu.setdefault(len(path) - 1, path)
    assert 13 in menu

    # Core vertices 1..13 become 0..12; the private two-poles use two fresh ranges.
    three = {edge(x - 1, y - 1) for x, y in heawood if x > 0}
    ports = [13, 27, 4]
    for start, outer_core in [(13, 0), (27, 12)]:
        three |= {edge(start + x, start + y) for x, y in two}
        three.add(edge(start + 1, outer_core))
    gadget = neighbors(41, three)
    assert sorted(i for i in range(41) if len(gadget[i]) == 2) == sorted(ports)
    assert all(len(ns) == 3 for i, ns in enumerate(gadget) if i not in ports)
    pair_counts = {}
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        pair_counts[f"{i},{j}"] = sum(
            len(path) == 41 for path in simple_paths(gadget, ports[i], ports[j])
        )
    assert pair_counts["0,1"] and not pair_counts["0,2"] and not pair_counts["1,2"]

    side = 6
    blocks = side * side
    rank = lambda x, y: side * (y % side) + ((x - 1 + y) % side)
    macro = set()
    for y in range(side):
        for x in range(side):
            macro.add(edge(rank(x, y), rank(x + 1, y)))
            if (x + y) % 2 == 0:
                macro.add(edge(rank(x, y), rank(x, (y + 1) % side)))
    snake = {edge(i, (i + 1) % blocks) for i in range(blocks)}
    assert snake <= macro
    remainder = macro - snake
    assert all(len(ns) == 1 for ns in neighbors(blocks, remainder))

    node = lambda level, index, port: (level * blocks + index) * 41 + port
    graph_edges = set()
    seams = set()
    for level in range(2):
        for i in range(blocks):
            graph_edges.update(edge(node(level, i, x), node(level, i, y)) for x, y in three)
            if i < blocks - 1:
                graph_edges.add(edge(node(level, i, ports[1]), node(level, i + 1, ports[0])))
        for i, j in remainder:
            graph_edges.add(edge(node(level, i, ports[2]), node(level, j, ports[2])))
        seams.add(edge(node(level, blocks - 1, ports[1]), node(1 - level, 0, ports[0])))
    graph_edges.update(seams)
    n = 2 * blocks * 41
    graph = neighbors(n, graph_edges)
    assert len(graph_edges) * 2 == n * 3 and all(len(ns) == 3 for ns in graph)
    assert girth(graph) == 6

    def perimeter(lengths):
        cycle = []
        for level in range(2):
            for i in range(blocks):
                j = 2 * (level * blocks + i)
                local = ([13 + x for x in menu[lengths[j]]]
                         + list(range(13))
                         + [27 + x for x in reversed(menu[lengths[j + 1]])])
                cycle.extend(node(level, i, x) for x in local)
        used = {edge(x, y) for x, y in zip(cycle, cycle[1:] + cycle[:1])}
        assert len(cycle) == len(set(cycle)) == len(used)
        assert seams <= used <= graph_edges
        return cycle, used

    count = 4 * blocks
    longest, spine_edges = perimeter([13] * count)
    assert len(longest) == n
    position = {x: t for t, x in enumerate(longest)}
    spans = Counter()
    for x, y in graph_edges - spine_edges:
        if x // 41 != y // 41:
            d = abs(position[x] - position[y])
            spans[min(d, n - d)] += 1
    target = 1 << (n.bit_length() - 1)
    deficit = n - target
    stages = [{0: None}]
    for _ in range(count):
        step = {}
        for subtotal in stages[-1]:
            for length in sorted(menu):
                new = subtotal + 13 - length
                if new <= deficit:
                    step.setdefault(new, (subtotal, length))
        stages.append(step)
    lengths = []
    for stage in reversed(stages[1:]):
        deficit, length = stage[deficit]
        lengths.append(length)
    cycle, _ = perimeter(lengths[::-1])
    assert len(cycle) == target and deficit == 0
    return {
        "torus_side": side, "pole_order": 41, "graph_order": n, "edges": len(graph_edges),
        "girth": 6, "pole_spanning_port_counts": pair_counts,
        "two_pole_path_lengths": sorted(menu), "external_chord_spans": dict(sorted(spans.items())),
        "seam_cycle_length": len(cycle),
        "seam_cycle_sha256": sha256(",".join(map(str, cycle)).encode()).hexdigest(),
    }


report = json.dumps(calibrate(), indent=2, sort_keys=True)
if len(sys.argv) == 1:
    print(report)
else:
    assert json.loads(report) == json.loads(Path(sys.argv[1]).read_text())
    print("Exact port counts, girth, chord spans and literal two-seam cycle verified.")
