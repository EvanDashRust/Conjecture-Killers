"""Certify the two K6 models by an exhaustive residue assignment with pruning."""
from itertools import combinations

from mod12_templates import circuits


def residue_search(edges, pinned):
    initial = {i: 1 for i, edge in enumerate(edges) if edge in pinned}
    remaining = sorted(set(range(len(edges))) - initial.keys())
    all_cycles = circuits(edges)
    ordered = []
    # Each cycle is checked as soon as its last unknown edge is assigned.
    while remaining:
        def immediately_checkable(e):
            return sum(set(c).intersection(remaining) == {e} for c in all_cycles)

        e = max(remaining, key=immediately_checkable)
        remaining.remove(e)
        ordered.append(e)
    levels = [[] for _ in ordered]
    for c in all_cycles:
        unknown = [ordered.index(e) for e in c if e not in initial]
        if unknown:
            levels[max(unknown)].append(c)
        else:
            assert len(c) % 12 not in (4, 8)
    counts = [0] * (len(ordered) + 1)
    values = [1 if i in initial else 0 for i in range(len(edges))]

    def search(i):
        counts[i] += 1
        if i == len(ordered):
            return
        pending = ordered[i]
        forbidden = set()
        for c in levels[i]:
            offset = sum(values[e] for e in c if e != pending)
            forbidden.update(((4 - offset) % 12, (8 - offset) % 12))
        for value in range(12):
            if value not in forbidden:
                values[pending] = value
                search(i + 1)

    search(0)
    assert counts[-1] == 0, counts
    return len(all_cycles), counts


def run():
    k6 = list(combinations(range(6), 2))
    models = {
        'K6 with unit hexagon': {(i, i + 1) for i in range(5)} | {(0, 5)},
        'K6 with disjoint unit triangles': set(combinations(range(3), 2)) | set(combinations(range(3, 6), 2)),
    }
    for label, edges in models.items():
        print(label, residue_search(k6, edges))
    k33 = [(a, b) for a in range(3) for b in range(3, 6)]
    unit = {(0, 3), (1, 3), (1, 4), (2, 4), (2, 5), (0, 5)}
    edge_weights = dict.fromkeys(unit, 1)
    for e, w in zip(sorted(set(k33) - unit), (9, 11, 11)):
        edge_weights[e] = w
    lengths = sorted({sum(edge_weights[k33[i]] for i in c) for c in circuits(k33)})
    assert lengths == [6, 12, 14, 22, 24, 26, 34], lengths
    print('K3,3 with unit hexagon and odd matching paths', lengths)


if __name__ == '__main__':
    run()
