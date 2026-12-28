"""Literal checks for realized_grammar. No run with a proved regional bound."""
from fractions import Fraction
from itertools import product
from realized_grammar import (BARE, Physical, based, combine, covers, passes,
                              power, rigid, routes, skeletons, transition,
                              trial, verify_candidate, word_cutoff, words)


def read_graph(g):
    adj = [[] for _ in range(g.n)]
    for u, v in g.edges:
        assert u < v
        adj[u].append(v)
        adj[v].append(u)
    return adj


def physical(g, ports=True):
    # Vertex search, independent of the template edge-orientation code.
    adj = read_graph(g)
    lengths, cycles = set(), set()
    for start in range(g.n):
        todo = [(start, frozenset([start]))]
        while todo:
            u, sites = todo.pop()
            if start == 0 and u == 1 and ports:
                lengths.add(len(sites) - 1)
            if len(sites) >= 3 and start in adj[u]:
                cycles.add(len(sites))
            for v in adj[u]:
                if v > start and v not in sites:
                    todo.append((v, sites | {v}))
    return lengths, cycles


def body_check(b, expected):
    g = Physical.literal(b)
    assert g.n == b.order
    adj = read_graph(g)
    assert len(adj[0]) == len(adj[1]) == 2 and min(map(len, adj[2:])) >= 3
    for cut in range(g.n):
        seen = {int(cut == 0)}
        todo = list(seen)
        while todo:
            u = todo.pop()
            for v in adj[u]:
                if v != cut and v not in seen:
                    todo.append(v)
                    seen.add(v)
        assert len(seen) == g.n - 1
    L, C = physical(g)
    assert L == b.L and C == expected
    return L, C


fixture = ((0, 2), (0, 3), (1, 4), (1, 5), (2, 4), (2, 6),
           (3, 5), (3, 7), (4, 6), (5, 7), (6, 7))


def check_graphs():
    assert rigid(8, fixture)
    p, c = routes(8, fixture)
    all_bare = (BARE,) * len(fixture)
    assert transition(8, fixture, all_bare, p, c) is None

    # The C4-only predicate is deliberately relaxed to obtain nonempty
    # transitions. Every fixture below has an actual C8.
    def square(n):
        return n == 4

    b = transition(8, fixture, all_bare, p, c, square)
    base = {3, 5, 6, 7, 8}
    L, C = body_check(b, base)
    assert L == set(range(3, 8)) and 8 in C
    pairs = ((0, 1), (0, 1))
    P, C = routes(2, pairs)
    assert transition(2, pairs, (BARE, BARE), P, C, square) is None
    left = based((b,), (1, 1))
    right = based((b, b), (1, 1, 1))
    assert transition(2, pairs, (left, based((b,), (0, 1))), P, C, square) is None
    old = transition(2, pairs, (left, right), P, C, square)
    internal = base | combine([left.A, right.A])
    body_check(old, internal)
    costly = based((old,), (0, 0))
    assert not passes(costly.A, 9, Fraction(1, 2))
    assert passes(left.A, 9, Fraction(1, 2))
    assert covers(costly, left) and not covers(left, costly)
    assert 1 not in costly.A
    print("C4-only comparison of nonbare slots (both contain internal C8)")
    print("before", sorted(costly.A), costly.contacts, costly.open_order)
    print("after", sorted(left.A), left.contacts, left.open_order)
    def inserted(s, inside):
        links = all_bare[:-1] + (s,)
        root = transition(8, fixture, links, p, c, square)
        expected = inside | set().union(*(combine(links[i].A for i in cc) for cc in c))
        body_check(root, expected)
        return root

    before, after = inserted(costly, internal), inserted(left, base)
    assert after.L < before.L and after.order < before.order
    print("Orders after insertion on the indicated edge", before.order, after.order)
    filled = Physical.literal(b)
    filled.edge(0, 1)
    try:
        verify_candidate(filled)
    except AssertionError as ex:
        assert str(ex) == "dyadic in reconstructed object"
    else:
        raise AssertionError("Dyadic missed")
    # A selected join count is invariant under rearranging the inside joins.
    words_tested = chains = 0
    labels = set()
    for k in range(1, 4):
        for j in product([0, 1], repeat=k + 1):
            w = based((b,) * k, j)
            x = Physical(2)
            x.attach(w, 0, 1)
            x.build()
            assert x.n == w.open_order + 2
            assert tuple(map(len, read_graph(x)[:2])) == w.contacts
            L, C = physical(x)
            assert L == w.A and C == base
            words_tested += 1
            labels.add((w.A, w.contacts, w.open_order))
            if j[0] == j[-1] == 1:
                ring = Physical.close_chain(w)
                d = list(map(len, read_graph(ring)))
                assert d[0] == 2 and min(d[1:]) >= 3
                _, closed = physical(ring, ports=False)
                assert closed == w.A | base
                chains += 1
    got = {(w.A, w.contacts, w.open_order) for w in words([b], 40, 3)}
    assert got == labels
    print("Literal serial joins, records, closed chains", words_tested, len(got), chains)


def cutoff_and_transitions():
    # Literal cycle and path enumeration is separate from the menu tests.
    counts = []
    for B in (4, 5, 6, 7):
        result, data = trial(B, Fraction(10), Fraction(1, 10))
        assert result == "COVERED_AT_INPUT_BOUND_ONLY" and not data["body_menus"]
        counts.append(data["assignments"])
    print("Assumed B = 4,5,6,7 only. Assignments", counts)
    print("No such B was proved. This is a transition control only.")
    placed = 0
    for n, edges in skeletons(7):
        if n < 4:
            continue
        paths, cycles = routes(n, edges)
        b = transition(n, edges, (BARE,) * len(edges), paths, cycles, lambda _: False)
        L, C = body_check(b, set(map(len, cycles)))
        assert L == set(map(len, paths))
        assert any(map(power, C))
        placed += 1
    print("Bare layouts compared to physical vertex search", placed)


def slopes():
    tested = 0
    for D in range(3, 51):
        for B in (4, 9, 60, 50000):
            for J in (Fraction(1), Fraction(23, 4), Fraction(200)):
                gamma = Fraction(2, D)
                assert word_cutoff(B, J, gamma, D, gamma, False) is None
                cutoff = word_cutoff(B, J, gamma, D, gamma, True)
                assert cutoff > 4 * J * B
                assert 2 * (cutoff - D) - D * D - 1 >= cutoff
                for n in (2 * B + 1, 4 * B, 721 * B):
                    assert 3 + 4 * J * n / cutoff < Fraction(3 * n, B)
                tested += 1
    print("Partial-bound cutoff tests", tested)


if __name__ == "__main__":
    assert __debug__
    cutoff_and_transitions()
    check_graphs()
    slopes()
