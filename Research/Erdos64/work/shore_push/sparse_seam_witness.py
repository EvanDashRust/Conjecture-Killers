"""Physical switch chain and a degree-deficient countermodel to spectrum transfer."""

import argparse
from collections import Counter
import json
from pathlib import Path


def vertex(graph):
    graph.append(set())
    return len(graph) - 1


def edge(graph, a, b):
    assert a != b and b not in graph[a] and a not in graph[b]
    graph[a].add(b)
    graph[b].add(a)


def arm(graph, a, b, length):
    for _ in range(length - 1):
        w = vertex(graph)
        edge(graph, a, w)
        a = w
    edge(graph, a, b)


def paths(graph, a, b):
    def visit(v, sequence, used):
        if v == b:
            yield sequence
            return
        for w in sorted(graph[v] - used):
            yield from visit(w, sequence + [w], used | {w})
    yield from visit(a, [a], {a})


def cycle_counts(graph):
    # The least site starts each cycle, and its neighbors fix one orientation.
    counts = Counter()
    for start in range(len(graph)):
        def visit(v, first, used):
            if start in graph[v] and first < v:
                counts[len(used)] += 1
            for w in graph[v] - used:
                if w > start:
                    visit(w, first, used | {w})
        for v in graph[start]:
            if v > start:
                visit(v, v, {start, v})
    return dict(sorted(counts.items()))


def witness():
    graph = []
    s, t, fork = (vertex(graph) for _ in range(3))
    for length in (4, 8, 10, 14):
        arm(graph, s, t, length)
    edge(graph, s, fork)
    for length in (6, 8):
        arm(graph, fork, t, length)
    p_order = len(graph)
    p_paths = {len(path) - 1 for path in paths(graph, s, t)}
    joints = [vertex(graph) for _ in range(5)]
    for u, v, long_arm in zip(joints, joints[1:], (3, 11, 12, 12)):
        arm(graph, u, v, 2)
        arm(graph, u, v, long_arm)
    q_paths = {len(path) - 1 for path in paths(graph, joints[0], joints[-1])}
    powers = {2**k for k in range(2, len(graph).bit_length())}
    misses = {k for k in range(1, 15) if all(k + q + 2 not in powers for q in q_paths)}
    assert misses == p_paths == {4, 7, 8, 9, 10, 14}
    assert q_paths == {8, 9, 17, 18, 19, 27, 28, 29, 37, 38}
    seams = [[s, joints[0]], [t, joints[-1]]]
    for u, v in seams:
        edge(graph, u, v)
    counts = cycle_counts(graph)
    assert not powers.intersection(counts)
    degrees = Counter(map(len, graph))
    assert min(degrees) == 2
    return dict(p_order=p_order, q_order=len(graph) - p_order, terminals=[s,t],
                joints=joints, seam_edges=seams, order=len(graph),
                degree_counts=dict(sorted(degrees.items())),
                p_spectrum=sorted(p_paths), q_spectrum=sorted(q_paths),
                missed_lengths_through_14=sorted(misses), tested_dyadics=sorted(powers),
                cycle_counts=counts,
                edges=[[v,w] for v,row in enumerate(graph) for w in sorted(row) if v < w])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    data = witness()
    if args.check:
        assert json.loads(json.dumps(data)) == json.loads(args.check.read_text(encoding="utf8"))
        print(f"Verified {data['order']} vertices, {len(data['edges'])} edges, "
              f"{sum(data['cycle_counts'].values())} simple cycles, "
              f"{data['degree_counts'][2]} bivalent vertices.")
    else:
        print(json.dumps(data, indent=2))
