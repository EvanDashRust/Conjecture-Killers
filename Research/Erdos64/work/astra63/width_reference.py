#!/usr/bin/env python3
"""Independent introduction-order search for T(p), p <= 4.

Run with Python 3.10+ from the Erdős 64 workspace, for example
    python work/astra63/width_reference.py 3 8
    python work/astra63/width_reference.py 4 8 --replay

The first argument is the pathwidth and the second the maximum dyadic
length to exclude. CLOSED proves bounded-length forcing. A WITNESS
avoids only the requested lengths. UNRESOLVED proves nothing.

Keep up to p vertices. Introduce one more with arbitrary edges back to
the survivors, then forget one of the p+1 if full. This is complete.
In an introduction/forgetting word one can postpone every forget until
space is needed. Each time the enlarged bag has p+1 vertices, forget
one that is absent before the next introduction in the original word,
or any if there is no next introduction. Extra overlaps need no edges.

Check the degree of each vertex at forgetting, capping at three.
The other data retained are all systems of vertex-disjoint nontrivial
paths with both ends of each path still active. A descriptor specifies
the pairs of ends and every occupied active vertex. For each descriptor
record a bit set of possible TOTAL lengths up to bound-2. The empty
system has total zero. With p <= 4 at most two paths can occur.

On introduction, a new simple cycle uses two edges to old vertices and
ONE old path between them. The test is exact, using just the descriptor
of that path with any allowed occupied set. To update path systems use
zero, one or two edges at the new vertex. Cutting those edges out of
any system leaves a system on the previous frontier after discarding
isolated vertices. Conversely the new edges may touch only unused
vertices or path ends, and must not close a path. Discard any result
with an endpoint forgotten. Lengths can only grow, so longer systems
can be ignored. Every operation depends only on the stored data.

Quotient by all permutations of the active vertices, sorting degree
first. Accept as soon as all active vertices can be forgotten.
"""

import argparse
from collections import Counter, deque
from functools import cache
from itertools import combinations, permutations
from operator import itemgetter


@cache
def descriptors(n):
    """Pairs of ends, mask of occupied active vertices."""
    rows = [((), 0)]
    for a, b in combinations(range(n), 2):
        bits = (1 << a) | (1 << b)
        for occupied in range(1 << n):
            if occupied & bits == bits:
                rows.append((((a, b),), occupied))
    if n == 4:
        for i in range(1, 4):
            others = tuple(j for j in range(1, 4) if j != i)
            rows.append((((0, i), others), 15))
    return rows


def relabel(pairs, occupied, keep):
    """The old label of new slot j is keep[j]."""
    pairs = tuple(sorted(tuple(sorted((keep.index(a), keep.index(b))))
                         for a, b in pairs))
    mask = sum(1 << j for j, i in enumerate(keep) if occupied >> i & 1)
    return pairs, mask


@cache
def permutations_for(degrees):
    n = len(degrees)
    ordered = tuple(sorted(degrees))
    rows = descriptors(n)
    to_index = {row: i for i, row in enumerate(rows)}
    actions = []
    for perm in permutations(range(n)):
        if tuple(degrees[i] for i in perm) != ordered:
            continue
        inverse = tuple(perm.index(i) for i in range(n))
        order = [to_index[relabel(pairs, occ, inverse)] for pairs, occ in rows]
        getter = itemgetter(*order) if len(order) > 1 else tuple
        actions.append((getter, perm))
    return ordered, actions


@cache
def possible_closures(n, neighbors):
    return tuple(i for i, (pairs, _) in enumerate(descriptors(n))
                 if len(pairs) == 1 and all(neighbors >> a & 1 for a in pairs[0]))


@cache
def path_updates(n, neighbors, forget):
    """Build a transition table independently of the current path lengths."""
    keep = tuple(i for i in range(n + 1) if i != forget)
    target = {row: i for i, row in enumerate(descriptors(len(keep)))}
    updates = []
    for source, (pairs, occ) in enumerate(descriptors(n)):
        mate = {i: j for a, b in pairs for i, j in ((a, b), (b, a))}
        usable = [i for i in range(n) if neighbors >> i & 1
                  and (not (occ >> i & 1) or i in mate)]
        for k in range(3):
            for touched in combinations(usable, k):
                if k == 2 and mate.get(touched[0]) == touched[1]:
                    continue
                paths = [pair for pair in pairs if not set(touched).intersection(pair)]
                used = occ
                if k:
                    used |= 1 << n
                    for i in touched:
                        used |= 1 << i
                    ends = tuple(mate.get(i, i) for i in touched)
                    paths.append(ends if k == 2 else (ends[0], n))
                if any(forget in pair for pair in paths):
                    continue
                dest = target[relabel(paths, used, keep)]
                updates.append((source, dest, k))
    return len(target), updates


def transitions(state, width, forbidden, length_mask):
    defects, degrees, table = state
    n = len(degrees)
    for neighbors in range(1 << n):
        if any(table[i] & forbidden for i in possible_closures(n, neighbors)):
            continue
        new = tuple(min(3, d + (neighbors >> i & 1)) for i, d in enumerate(degrees))
        new += (min(3, neighbors.bit_count()),)
        # The out-of-range sentinel n+1 means no forgetting yet.
        for forget in range(n + 1) if n == width else (n + 1,):
            total = defects
            if forget <= n:
                if new[forget] < 2:
                    continue
                total += new[forget] == 2
                if total > 2:
                    continue
            left = new[:forget] + new[forget + 1:]
            size, updates = path_updates(n, neighbors, forget)
            out = [0] * size
            for source, dest, k in updates:
                out[dest] |= (table[source] << k) & length_mask
            ordered, actions = permutations_for(left)
            best, perm = min((getter(out), p) for getter, p in actions)
            if length_mask <= 255:
                best = bytes(best)
            yield (total, ordered, best), (neighbors, forget), perm


# Short controls, printed by the search below. Indices use the current
# canonical order. Replay reconstructs physical edges and checks cycles
# by a second method that does not use the frontier tables.
CONTROLS = {
    (3, 4): [(0, 1), (0, 2), (1, 3), (3, 1), (5, 2), (2, 1), (3, 1), (7, 0)],
    (4, 8): [(0, 1), (0, 2), (0, 3), (1, 4), (3, 4), (11, 4), (2, 1),
             (10, 3), (6, 1), (4, 2), (12, 2), (0, 3), (9, 3), (9, 3),
             (4, 2), (10, 3), (13, 2), (1, 2), (7, 0)],
}


def replay(start, steps, search_args, lengths):
    active = []
    graph = [set() for _ in steps]
    state = start
    for v, op in enumerate(steps):
        state, perm = next((t, p) for t, move, p in transitions(state, *search_args)
                           if move == op)
        neighbors, forget = op
        for i, u in enumerate(active):
            if neighbors >> i & 1:
                graph[v].add(u)
                graph[u].add(v)
        active.append(v)
        assert len(active) <= search_args[0] + 1
        del active[forget:forget + 1]
        active = [active[i] for i in perm]
    degrees = list(map(len, graph))
    assert min(degrees) >= 2 and degrees.count(2) <= 2
    counts = Counter()

    # The smallest vertex starts each cycle. Only one orientation counts.
    for i in range(len(graph)):
        stack = [(i,)]
        while stack:
            path = stack.pop()
            for v in graph[path[-1]]:
                if v == i and len(path) > 2 and path[1] < path[-1]:
                    counts[len(path)] += 1
                if v > i and v not in path:
                    stack.append(path + (v,))
    assert all(counts[d] == 0 for d in lengths)
    print("WITNESS order", len(graph), "steps", steps)
    print("edges", [(u, v) for u, row in enumerate(graph) for v in sorted(row) if u < v])
    print("degrees", degrees)
    print("cycle counts", sorted(counts.items()))


def search(width, bound, budget, control):
    lengths = [1 << k for k in range(2, bound.bit_length())]
    forbidden = sum(1 << (d - 2) for d in lengths)
    args = (width, forbidden, (1 << (bound - 1)) - 1)
    start = (0, (), (1,))
    if control:
        replay(start, CONTROLS[width, bound], args, lengths)
        return
    seen = {start: None}
    queue = deque([start])
    histogram = []
    edges = 0
    while queue:
        histogram.append(len(queue))
        for _ in range(len(queue)):
            state = queue.popleft()
            defects, degrees, _ = state
            if degrees and min(degrees) >= 2 and defects + degrees.count(2) <= 2:
                steps = []
                while state != start:
                    state, move = seen[state]
                    steps.append(move)
                replay(start, steps[::-1], args, lengths)
                return
            for target, move, _ in transitions(state, *args):
                edges += 1
                if target not in seen:
                    if len(seen) >= budget:
                        print("UNRESOLVED state budget", budget)
                        return
                    seen[target] = (state, move)
                    queue.append(target)
    print("CLOSED states", len(seen), "transitions", edges)
    print("BFS layer sizes", histogram)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("width", type=int, choices=(1, 2, 3, 4))
    parser.add_argument("bound", type=int, choices=(4, 8, 16))
    parser.add_argument("--budget", type=int, default=600000)
    parser.add_argument("--replay", action="store_true", help="verify a stored positive control")
    options = parser.parse_args()
    if options.replay and (options.width, options.bound) not in CONTROLS:
        parser.error("a stored control exists only for (3, 4) and (4, 8)")
    search(options.width, options.bound, options.budget, options.replay)
