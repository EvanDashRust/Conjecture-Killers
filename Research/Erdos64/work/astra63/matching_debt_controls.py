"""Exact small-graph checks for the matching-cut debt controls. No dependencies beyond this checkout."""

from collections import Counter
from itertools import combinations, permutations

from four_port_obstruction import cyc, graph, paths


TRIANGLE = [(0, 1), (1, 2), (0, 2)]
SEVEN = [(0, 5), (0, 6), (1, 3), (1, 6), (2, 4), (2, 5), (3, 4), (3, 6), (4, 5)]


def cycle_spectrum(adj):
    return {len(cycle) for cycle in cyc(adj)}


def connected(adj, vertices):
    vertices = set(vertices)
    if not vertices:
        return False
    reached = {min(vertices)}
    stack = list(reached)
    while stack:
        new = (adj[stack.pop()] & vertices) - reached
        reached.update(new)
        stack.extend(new)
    return reached == vertices


def check_host(adj, bivalents, spectrum):
    sites = set(range(len(adj)))
    assert connected(adj, sites)
    assert all(connected(adj, sites - {v}) for v in sites)
    assert {v for v in sites if len(adj[v]) == 2} == bivalents
    assert all(len(adj[v]) == 3 for v in sites - bivalents)
    assert cycle_spectrum(adj) == spectrum
    assert all(length & (length - 1) for length in spectrum)


def donor(n, internal, seams, mask):
    """Identify disjoint chosen pairs; coalesce parallel edges in the simple quotient."""
    assert len({v for edge in seams for v in edge}) == 2 * len(seams)
    reps = list(range(n))
    edges = list(internal)
    for i, (a, b) in enumerate(seams):
        if mask & (1 << i):
            reps[b] = a
        else:
            edges.append((a, b))
    ids = {rep: i for i, rep in enumerate(sorted(set(reps)))}
    result = {tuple(sorted((ids[reps[a]], ids[reps[b]]))) for a, b in edges}
    assert all(a != b for a, b in result)
    return graph(len(ids), result)


def ring_lobes():
    # The effective lobe A consists of a triangle, its seam, and a short-pair seven-pole.
    # Each of B, C and E is a long-pair seven-pole.
    pieces = [(3, TRIANGLE, 0, 1), (7, SEVEN, 0, 1)] + [(7, SEVEN, 1, 2)] * 3
    internal = []
    sockets = []
    offset = 0
    for n, edges, left, right in pieces:
        internal.extend((offset + a, offset + b) for a, b in edges)
        sockets.append((offset + left, offset + right))
        offset += n
    all_seams = [(b, sockets[(i + 1) % 5][0]) for i, (_, b) in enumerate(sockets)]
    internal.append(all_seams[0])
    return offset, internal, all_seams[1:], [
        (range(0, 10), sockets[0][0], sockets[1][1]),
        (range(10, 17), *sockets[2]),
        (range(17, 24), *sockets[3]),
        (range(24, 31), *sockets[4]),
    ]


def induced_edges(edges, ordered_sites):
    renumber = {old: new for new, old in enumerate(ordered_sites)}
    return [(renumber[u], renumber[v]) for u, v in edges if u in renumber and v in renumber], renumber


def verify_lobes():
    n, internal, seams, lobes = ring_lobes()
    adj = graph(n, internal + seams)
    lengths = {3, 5, 6, 7} | set(range(17, 32))
    check_host(adj, {2, 5, 10, 17, 24}, lengths)
    assert all(len(adj[v]) == 3 for edge in seams for v in edge)
    for a, b in seams:
        assert not (adj[a] & adj[b])
    for dropped in combinations(seams, 2):
        assert not connected(graph(n, [e for e in internal + seams if e not in dropped]), range(n))
        for edge in dropped:
            assert connected(graph(n, [e for e in internal + seams if e != edge]), range(n))

    charged = []
    for sites, a, b in lobes:
        edges, rename = induced_edges(internal, sites)
        local = graph(len(sites), edges)
        charged.append({len(p) for p in paths(local, rename[a], rename[b])})
    assert charged == [set(range(5, 11))] + [set(range(4, 8))] * 3
    for size in (1, 2, 3):
        for subset in combinations(range(4), size):
            sums = {0}
            for index in subset:
                sums = {a + b for a in sums for b in charged[index]}
            assert sums & {4, 8, 16}
        for start in range(4):
            indices = [(start + i) % 4 for i in range(size)]
            sites = [v for i in indices for v in lobes[i][0]]
            effective_edges = internal + [seams[i] for i in indices[:-1]]
            edges, rename = induced_edges(effective_edges, sites)
            a, b = rename[lobes[indices[0]][1]], rename[lobes[indices[-1]][2]]
            assert (a, b) not in edges and (b, a) not in edges
            edges.append((a, b))
            closed = graph(len(sites), edges)
            assert any(len(c) in {4, 8, 16} and any(
                {c[k], c[(k + 1) % len(c)]} == {a, b} for k in range(len(c))
            ) for c in cyc(closed))

    physical = {}
    required = {frozenset(pair) for pair in seams}
    for cycle in cyc(adj):
        if 17 <= len(cycle) <= 20:
            edges_on_cycle = {frozenset((v, cycle[i - 1])) for i, v in enumerate(cycle)}
            if required <= edges_on_cycle:
                physical[len(cycle)] = cycle
    for mask in range(1, 16):
        assert 16 in cycle_spectrum(donor(n, internal, seams, mask))
        collapse = {b: a for i, (a, b) in enumerate(seams) if mask & (1 << i)}
        cycle = physical[16 + mask.bit_count()]
        word = [collapse.get(v, v) for v in cycle]
        projected = [v for i, v in enumerate(word) if v != word[i - 1]]
        assert len(projected) == len(set(projected)) == 16
    print("four lobes: 31 sites, five bivalents, physical cycle lengths", sorted(lengths))
    print("charged menus", [sorted(row) for row in charged])
    print("14 proper subcollections, 12 contiguous edge completions, 15/15 nonempty seam subsets with C16 and a checked lift")


def connected_bond():
    internal = [(off + u, off + v) for off in (0, 3, 6) for u, v in TRIANGLE]
    internal += [(9, 10), (10, 11), (11, 12), (12, 13), (13, 9)]
    for seq in ([1, 14, 15, 16, 17, 18, 7], [4, 19, 20, 21, 22, 10]):
        internal.extend(zip(seq, seq[1:]))
    # Orient every seam from the first shore to the second to enumerate all bijections.
    seams = [(2, 3), (6, 5), (8, 9), (0, 11)]
    return 23, internal, seams


def verify_connected_bond():
    n, internal, seams = connected_bond()
    adj = graph(n, internal + seams)
    lengths = {3, 5} | set(range(9, 16)) | set(range(17, 24))
    check_host(adj, {12, 13} | set(range(14, 23)), lengths)
    first = {0, 1, 2, 6, 7, 8} | set(range(14, 19))
    second = set(range(n)) - first
    assert connected(adj, first) and connected(adj, second)
    assert {(u, v) for u in first for v in adj[u] & second} == set(seams)
    assert all(not (adj[u] & adj[v]) and len(adj[u]) == len(adj[v]) == 3 for u, v in seams)

    left, right = zip(*seams)
    counts = Counter()
    for order in permutations(right):
        changed_seams = list(zip(left, order))
        for mask in range(1, 16):
            possible = cycle_spectrum(donor(n, internal, changed_seams, mask))
            counts[min(possible & {4, 8})] += 1
    assert counts == {4: 120, 8: 240}
    print("connected bond: 23 sites, eleven bivalents, eight cubic seam endpoints, physical cycle lengths", sorted(lengths))
    print("smallest dyadic across all 24 bijections and 15 masks:", dict(sorted(counts.items())))


if __name__ == "__main__":
    verify_lobes()
    verify_connected_bond()
