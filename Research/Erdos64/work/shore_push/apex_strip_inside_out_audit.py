"""Independent inside-out verifier for clean unary two-terminal contexts.

The distinguished inner slot and outer terminals are unordered pairs. Insert
only physical edges, never the distinguished links. A fixed pair of local
lengths for series extensions accounts for both possible endpoint choices.
The classification of the only rigid context is a separate mathematical input.
"""

from collections import Counter
from itertools import product
import json


def path_to(graph, start, targets, lengths):
    limit = max(lengths)
    todo = [(start, 1 << start, 0)]
    while todo:
        vertex, seen, depth = todo.pop()
        if depth in lengths and vertex in targets:
            return True
        if depth == limit:
            continue
        for neighbor in graph[vertex]:
            bit = 1 << neighbor
            if not seen & bit:
                todo.append((neighbor, seen | bit, depth + 1))
    return False


def add_chains(old_graph, old_count, chains, outer):
    graph = [list(neighbors) for neighbors in old_graph]
    graph.extend([] for _ in range(old_count - len(graph)))
    for head, end, length in chains:
        for edge_step in range(1, length + 1):
            if edge_step == length:
                tail = end
            else:
                tail = len(graph)
                graph.append([])
            if head == tail or tail in graph[head]:
                return None
            if path_to(graph, head, {tail}, {3, 7}):
                return None
            graph[head].append(tail)
            graph[tail].append(head)
            head = tail

    exempt = {0, 1, *outer}
    marks = {v for v, nb in enumerate(graph) if len(nb) == 2 and v not in exempt}
    live = marks.copy()
    for mark in sorted(marks):
        live.remove(mark)
        if live and path_to(graph, mark, live, {2, 6}):
            return None
    return graph


def next_steps(g, residue, inner, graph_size, previous):
    left, right = inner
    if previous != "P":
        for length in (1, 2, 3):
            if length % g == residue:
                yield "P", residue, inner, graph_size, [(left, right, length)]

    if previous != "S":
        for a, b in product(range(4), repeat=2):
            if a + b == 0:
                continue
            size = graph_size
            outer = []
            links = []
            for old, length in zip(inner, (a, b)):
                if length:
                    new = size
                    size += 1
                    links.append((old, new, length))
                    outer.append(new)
                else:
                    outer.append(old)
            yield "S", (residue + a + b) % g, tuple(outer), size, links

    if g == 3 and residue == 1:
        for common, inner_only in (inner, inner[::-1]):
            outer_only = graph_size
            remaining = graph_size + 1
            links = [
                (common, remaining, 1), (remaining, outer_only, 1),
                (outer_only, inner_only, 1), (inner_only, remaining, 3),
            ]
            # Reversing the new terminal order gives the same future choices.
            yield "R", 2, (common, outer_only), graph_size + 2, links


def verify(g, limit=8):
    counts = Counter()

    def extend(graph, outer, phase, last, depth):
        counts[depth] += 1
        if depth == limit:
            raise AssertionError((g, outer, phase, graph))
        for kind, new_phase, ports, size, chains in next_steps(
            g, phase, outer, len(graph), last
        ):
            new_graph = add_chains(graph, size, chains, ports)
            if new_graph is not None:
                extend(new_graph, ports, new_phase, kind, depth + 1)

    for residue in range(g):
        extend([[], []], (0, 1), residue, None, 0)
    return counts


if __name__ == "__main__":
    for modulus in range(3, 10):
        depth_counts = verify(modulus)
        print(json.dumps({"modulus": modulus, "counts": depth_counts,
                          "max_length": max(depth_counts)}))
