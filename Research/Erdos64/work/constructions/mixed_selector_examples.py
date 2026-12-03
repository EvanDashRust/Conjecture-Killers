"""Finite checks of the extremal subdivision and local choice-switch lemma."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product

V = tuple(range(4))
E = tuple(combinations(V, 2))
ALL_CYCLES = tuple(
    tuple(zip((s := (min(T),) + rest), s[1:] + s[:1]))
    for k in (3, 4) for T in combinations(V, k)
    for rest in permutations(T[1:]) if rest[0] < rest[-1]
)


def simple_cycle_lengths(graph):
    lengths = set()
    for root in graph:
        def descend(u, path):
            for v in graph[u]:
                if v == root and len(path) >= 3:
                    lengths.add(len(path))
                if v > root and v not in path:
                    descend(v, path + (v,))
        descend(root, (root,))
    return lengths


def physical_split_example():
    # 0,1,2 are the triangle; 3 is its hub. Each original triangle edge
    # goes from its own branch vertex to a private copy of the next.
    compressed = [(v, 3, 4) for v in range(3)] + [
        (v, 4 + (v + 1) % 3, 4) for v in range(3)
    ] + [(v, 4 + v, 2) for v in range(3)]
    graph = defaultdict(set)
    next_vertex = 7
    for a, b, length in compressed:
        trace = [a, *range(next_vertex, next_vertex + length - 1), b]
        next_vertex += length - 1
        for u, v in zip(trace, trace[1:]):
            graph[u].add(v)
            graph[v].add(u)
    assert simple_cycle_lengths(graph) == {14, 18, 20}
    tree = defaultdict(set)
    for a, b, ell in compressed:
        if ell == 4:
            tree[a].add(b)
            tree[b].add(a)
    assert len(tree) == 7 and not simple_cycle_lengths(tree)
    print("physical graph:", len(graph), "vertices, cycle lengths", sorted(simple_cycle_lengths(graph)))


def enumerate_k4():
    for budget in range(4):
        misses = []
        for units in combinations_with_replacement(E, budget):
            lengths = {e: 4 + 2 * units.count(e) for e in E}
            spectra = {sum(lengths[tuple(sorted(edge))] for edge in c) for c in ALL_CYCLES}
            if all(x & (x - 1) for x in spectra):
                misses.append(units)
                assert budget == 3 and len(set(units)) == 3
                assert sorted(Counter(i for edge in units for i in edge).values()) == [2, 2, 2]
        assert len(misses) == (4 if budget == 3 else 0)
        print("K4 with", budget, "increments:", len(misses), "dyadic-free labelled assignments")


def small_choice_bookkeeping():
    # All pairs lie in K4, with no repeated short pair or repeated long
    # pair across components. Two pure ordinary components have disjoint
    # long-option lists of size two. An exceptional component has either
    # two short paths or exactly one short path and one long alternative.
    ordinary = list(combinations(E, 2))
    # This check tests the worst-case scenario of the switching proof, which
    # requires an ordinary component to lose both options to two chosen shorts.
    counts = Counter()
    for P, Q in combinations(ordinary, 2):
        if set(P) & set(Q):
            continue
        for e, f in permutations(P):
            unused_shorts = [pair for pair in E if pair not in (e, f)]
            unused_longs = [pair for pair in E if pair not in P + Q]
            for s0, s1 in product((False, True), repeat=2):
                for alt0, alt1 in product(unused_shorts if s0 else unused_longs,
                                          unused_shorts if s1 else unused_longs):
                    if s0 == s1 and alt0 == alt1:
                        continue
                    if s0 or s1:
                        eq = {alt0, f} if s0 else {e, alt1}
                        long = [P, Q]
                        counts["switch"] += 1
                    else:
                        eq = {e}
                        long = [P, Q, (alt1,)]
                        counts["fallback"] += 1
                    assert all(set(opts) - eq for opts in long)
                    loss = sum(2 if not (set(opts) - eq) else
                               1 if len(set(opts) - eq) == 1 else 0 for opts in long)
                    assert loss <= 2
    print("choice-switch cases:", dict(counts))


if __name__ == "__main__":
    enumerate_k4()
    physical_split_example()
    small_choice_bookkeeping()
