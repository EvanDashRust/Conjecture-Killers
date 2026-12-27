"""Finite tests for the actual-label shadow interface, separate from expansion."""

from itertools import combinations


# Pair-private tripods of an affine plane, all projections onto a subset of labels.
labels = set(range(9))
triples = [tuple(3 * x + (a * x + b) % 3 for x in range(3))
           for a in range(3) for b in range(3)]
triples += [tuple(3 * a + b for b in range(3)) for a in range(3)]
assert len({pair for edge in triples for pair in combinations(edge, 2)}) == 36


def add_edge(graph, a, b):
    graph.setdefault(a, set()).add(b)
    graph.setdefault(b, set()).add(a)


def expansion(selected):
    # Every leg has one interior site, distinct from the center.
    graph = {x: set() for x in selected}
    owner = {}
    for i, t in enumerate(triples):
        kept = selected.intersection(t)
        if len(kept) < 2:
            continue
        center = 9 + 4 * i
        owner[center] = i
        for j, x in enumerate(t):
            if x not in selected:
                continue
            mid = center + j + 1
            add_edge(graph, x, mid)
            add_edge(graph, mid, center)
            owner[mid] = i
    return graph, owner


def reachable(graph, start, omitted):
    seen = {start}
    pending = [start]
    while pending:
        v = pending.pop()
        for x in graph[v]:
            if x not in seen and x not in omitted:
                seen.add(x)
                pending.append(x)
    return seen


def shadow(selected, disabled):
    graph = {x: set() for x in selected}
    for i, t in enumerate(triples):
        if i not in disabled:
            for x, y in combinations(selected.intersection(t), 2):
                add_edge(graph, x, y)
    return graph


def verify_expansions():
    physical = {}
    pairs = deletions = 0
    for mask in range(512):
        selected = {v for v in labels if (mask >> v) & 1}
        graph, owner = expansion(selected)
        physical[mask] = set(graph)
        for other in range(mask):
            if not mask & other:
                assert not physical[mask].intersection(physical[other])
                pairs += 1
        # Disable an entire tripod on any internal loss. Test reachability
        # only in this direction, as an unaffected pair may still connect.
        for count in range(3):
            for cut in combinations(graph, count):
                missing = set(cut)
                disabled = {owner[x] for x in missing if x in owner}
                expected = shadow(selected - missing, disabled)
                remaining = set(expected)
                while remaining:
                    v = next(iter(remaining))
                    component = reachable(expected, v, set())
                    assert component <= reachable(graph, v, missing)
                    remaining -= component
                deletions += 1
    print("Disjoint pairs of distinct expansion sets", pairs)
    print("Physical deletion comparisons", deletions)


def verify_theta():
    graph, owner = expansion(labels)
    tests = 0
    for i, triple in enumerate(triples):
        forbidden = {site for site, ident in owner.items() if ident == i}
        other = set(graph) - forbidden
        for sink in triple:
            sources = set(triple) - {sink}
            # Menger rank test. The common sink has capacity two.
            for loss in other - {sink}:
                connected = reachable(graph, sink, forbidden | {loss})
                assert connected & sources
                tests += 1
        # Any surviving direct-to-source path needs an intermediate label.
        for a, b in combinations(triple, 2):
            remaining = reachable(graph, a, forbidden | (labels - {a, b}))
            assert b not in remaining
    print("One-site fan cut tests", tests)


if __name__ == "__main__":
    assert __debug__
    verify_expansions()
    verify_theta()
