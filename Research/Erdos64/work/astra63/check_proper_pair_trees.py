"""Finite checks of the proof steps in proper_pair_trees.md, Python stdlib.

These are controls of the numerical and graph interfaces. They do not assert
that an arbitrary pair matrix is realizable by a physical full body.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random


def power_above(x):
    return 1 << x.bit_length()


def below(x):
    return 1 << ((x - 1).bit_length() - 1)


def safe(lo, hi):
    return hi < 1 << (lo - 1).bit_length()


def sites(mask):
    return tuple(i for i in range(mask.bit_length()) if mask >> i & 1)


def separates(A, i, j):
    return ((A >> i) ^ (A >> j)) & 1


def all_pairs(t):
    return list(combinations(range(t), 2))


def solve(t, r):
    """Bland simplex on the free-leaf dual (6), with secondary objective.

    Here r in the LP code denotes the paid pair array c of the note.
    It is positive, so zero is dual feasible. The reduced costs of the
    original slacks in the first objective row give the primal x in (5).
    Everything, including the tie break, uses rational arithmetic.
    """
    E = all_pairs(t)
    if t == 2:
        return {E[0]: F(1)}, {1: F(r[E[0]])}
    full = (1 << t) - 1
    cuts = [a for a in range(1, full) if not (a & 1)
            and 2 <= a.bit_count() <= t - 2]
    starts = [1 << i for i in range(t)]
    sets = starts + starts + cuts
    signs = [1] * t + [-1] * t + [1] * len(cuts)
    n = len(sets)
    m = len(E)
    table = []
    for j, e in enumerate(E):
        table.append([F(s * separates(A, *e)) for s, A in zip(signs, sets)]
                     + [F(j == k) for k in range(m)] + [F(r[e])])
    table.append([-F(s) for s in signs] + [F(0)] * (m + 1))
    table.append([F(0)] * (2 * t)
                 + [F(a.bit_count() * (t - a.bit_count())) for a in cuts]
                 + [F(0)] * (m + 1))
    basic = list(range(n, n + m))
    while True:
        entering = next((j for j in range(n + m)
                         if (table[m][j], table[m + 1][j]) < (0, 0)), None)
        if entering is None:
            break
        k = min((table[i][-1] / table[i][entering], basic[i], i)
                for i in range(m) if table[i][entering] > 0)[2]
        pivot = table[k][entering]
        table[k] = [v / pivot for v in table[k]]
        for i, row in enumerate(table):
            a = row[entering]
            if i != k and a:
                table[i] = [u - a * v for u, v in zip(row, table[k])]
        basic[k] = entering
    sol = [F(0)] * n
    for i, j in enumerate(basic):
        if j < n:
            sol[j] = table[i][-1]
    assert min(sol) >= 0
    leaf = {1 << i: sol[i] - sol[i + t] for i in range(t)}
    charge = leaf | {a: sol[2 * t + k] for k, a in enumerate(cuts)
                     if sol[2 * t + k]}
    x = dict(zip(E, table[m][n:n + m]))
    assert sum(charge.values()) == table[m][-1]
    assert sum(r[e] * x[e] for e in E) == table[m][-1]
    return x, charge


def verify(t, r, x, charge):
    """Independently check primal, dual, laminarity and tree realization."""
    full = (1 << t) - 1
    assert min(x.values()) >= 0
    for mask in range(1, full):
        mass = sum(x[p] for p in x if separates(mask, *p))
        assert mass >= 1
        if mask.bit_count() in (1, t - 1) or mask in charge:
            assert mass == 1
    internal = [a for a in charge if a.bit_count() >= 2]
    assert all(charge[a] > 0 for a in internal)
    for a, b in combinations(internal, 2):
        assert a & b in (0, a, b)
    assert len({min(a, full ^ a) for a in charge}) == len(charge)
    if t == 2:
        edges = {1: (1, 2)}
    else:
        top = full ^ 1
        edges = {1: (1, top)}
        for a in charge:
            if a == 1:
                continue
            parent = min((b for b in internal + [top] if a != b and a & b == a),
                         key=int.bit_count)
            edges[a] = (a, parent)
    degrees = Counter(u for e in edges.values() for u in e)
    assert len(edges) + 1 == len(degrees)
    assert all(k == 1 if u.bit_count() == 1 else k >= 3
               for u, k in degrees.items())
    cost = {}
    route = {}
    nodes = {}
    for e in x:
        i, j = e
        used = {a for a in edges if separates(a, i, j)}
        incidence = Counter(v for a in used for v in edges[a])
        assert {v for v, count in incidence.items() if count == 1} == {1 << i, 1 << j}
        assert max(incidence.values()) <= 2
        route[e] = used
        nodes[e] = set(incidence)
        cost[e] = sum(charge[a] for a in used)
        assert cost[e] <= r[e] and (not x[e] or cost[e] == r[e])
    assert sum(charge.values()) == sum(x[e] * cost[e] for e in x)
    return cost, route, nodes


def matchings(remaining):
    if not remaining:
        yield ()
        return
    i = remaining[0]
    for k in range(1, len(remaining)):
        for suffix in matchings(remaining[1:k] + remaining[k + 1:]):
            yield ((i, remaining[k]),) + suffix


def check_matchings(t, cost, route, nodes, count):
    """All endpoint subsets, all physically disjoint old traversals and
    every possible repair matching, even ones not needed by the proof."""
    for mask in range(1 << t):
        if mask.bit_count() < 4 or mask.bit_count() % 2:
            continue
        match = list(matchings(sites(mask)))
        visits = [(sum(cost[e] for e in m),
                   Counter(a for e in m for a in route[e]),
                   len(set().union(*(nodes[e] for e in m))) ==
                   sum(len(nodes[e]) for e in m)) for m in match]
        for old, old_use, disjoint in visits:
            if not disjoint:
                continue
            for new, new_use, _ in visits:
                count["repair_matchings"] += 1
                assert old <= new
                assert all(new_use[a] >= old_use[a] for a in old_use)
                assert all((new_use[a] - old_use[a]) % 2 == 0
                           for a in new_use.keys() | old_use.keys())
                count["strict_charge_increase"] += int(new > old)


def check_orders(t, charge, rng, count):
    full = (1 << t) - 1
    split = {min(a, full ^ a) for a in charge}
    for _ in range(20):
        ranks = [rng.randrange(t) for _ in range(t)]
        flags = set()
        for rank in range(t):
            A = sum(1 << i for i, v in enumerate(ranks) if v <= rank)
            if min(A, full ^ A) in split:
                flags.add(min(A, full ^ A))
        assert len(flags) <= t - 1
        count["bridge_orders"] += 1


def controls():
    # Negative leaf charge despite the complete one-pair inequalities.
    # Put contacts at 8,0,16 on the path 0..16.
    d = {(0, 1): 8, (0, 2): 8, (1, 2): 16}
    r = {(0, 1): 5, (0, 2): 5, (1, 2): 12}
    powers = {(0, 1): 128, (0, 2): 128, (1, 2): 512}
    ell = {e: powers[e] - r[e] for e in r}
    assert ell[0, 1] + ell[0, 2] < ell[1, 2]
    assert all(safe(ell[e] + d[e], 2 * ell[e] + d[e]) for e in r)
    r = {e: F(2 * v + 1, 2) for e, v in r.items()}
    x, a = solve(3, r)
    verify(3, r, x, a)
    assert a[1] == F(-3, 4)
    print("Nontriangular three-pair control, negative leaf", a[1])

    # Core with two cherries 01|23, leaf branches length ten and middle
    # edge length one. The optimized tree uses the OTHER split 02|13.
    d = {e: (20 if e in ((0, 1), (2, 3)) else 21) for e in all_pairs(4)}
    r = {e: (12 if e in ((0, 2), (1, 3)) else 18) for e in all_pairs(4)}
    for e in r:
        ell = 256 - r[e]
        assert safe(ell + d[e], 2 * ell + d[e])
    r = {e: F(2 * v + 1, 2) for e, v in r.items()}
    x, a = solve(4, r)
    cost, route, nodes = verify(4, r, x, a)
    assert sum(a.values()) == 31
    # Without the nonsingleton cut constraints this matching costs 25.
    old = ((0, 2), (1, 3))
    assert sum(r[e] for e in old) == 25
    assert nodes[old[0]].isdisjoint(nodes[old[1]])
    new = ((0, 1), (2, 3))
    assert sum(cost[e] for e in new) == 37
    assert sum(d[e] for e in new) == 40
    # Negative control: repairing overlapping old routes can lower charge.
    assert not nodes[new[0]].isdisjoint(nodes[new[1]])
    print("Four contacts: degree-only optimum 25, cut-constrained 31")
    print("Repeated-tree circuit: unit 40, old charge 25, split charge 37")
    return cost


def split_words(cost):
    """Split all orders and orientations of six visits to three regions.

    Each turn is (region, entry contact, exit contact). Every intervening
    gap keeps its own identity throughout. The gap paths here are formal
    disjoint unit paths, not independent calls to any physical pair menu.
    """
    def q(T):
        _, x, y, _ = T
        return cost[tuple(sorted((x, y)))]

    def split(word):
        regions = [turn[0] for turn in word]
        repeated = next((a for a in regions if regions.count(a) > 1), None)
        if repeated is None:
            return [word]
        pos = [i for i, tip in enumerate(word) if tip[0] == repeated]
        subcircuits = []
        ext = word + word
        for start, stop in zip(pos, pos[1:] + [pos[0] + len(word)]):
            _, _, end, gap_id = ext[start]
            _, begin, _, _ = ext[stop]
            new = ((repeated, begin, end, gap_id),) + ext[start + 1:stop]
            subcircuits += split(new)
        return subcircuits

    turns = [(a, i, i + 2, 2 * a + i) for a in range(3) for i in range(2)]
    total = 0
    for perm in permutations(turns[1:]):
        std = (turns[0],) + perm
        for signs in product(range(2), repeat=len(std) - 1):
            word = tuple((a, j, i, g) if rev else (a, i, j, g)
                         for (a, i, j, g), rev in zip(std, (0,) + signs))
            pieces = split(word)
            assert all(len({v[0] for v in w}) == len(w) for w in pieces)
            assert sorted(v[-1] for w in pieces for v in w) == list(range(6))
            assert sum(q(v) for w in pieces for v in w) >= sum(q(v) for v in word)
            total += 1
    print("Oriented three-region repeated-visit words", total)


def simple_circuit(E):
    adj = {}
    for x, y in E:
        adj.setdefault(x, []).append(y)
        adj.setdefault(y, []).append(x)
    if not adj or any(len(v) != 2 for v in adj.values()):
        return False
    queue = [next(iter(adj))]
    seen = set(queue)
    for x in queue:
        for y in adj[x]:
            if y not in seen:
                queue.append(y)
                seen.add(y)
    return len(seen) == len(adj)


def path_core_test(rng):
    """Fix a core path. Every selected chord belongs to a different region.

    Exhaust its simple circuit tests by all subsets of chords: in a tree
    the parity completion is unique. Only the whole-system survivors are
    used for the no-three-visits conclusion.
    """
    count = Counter()
    for _ in range(1800):
        L = rng.randrange(9, 30)
        base = power_above(4 * L)
        F = rng.sample([(x, y) for x in range(L)
                        for y in range(x + 3, L + 1)], rng.randrange(2, 7))
        data = []
        for u, v in F:
            b = v - u
            a = rng.randint(0, min(2, b - 3))
            r = rng.randint((b + a + 2) // 2, b - 1)
            D = base << rng.randrange(2)
            ell = D - r
            assert ell >= 3 * L and 1 <= r < b <= 2 * r - a - 1
            units = ((1 << b) - 1) << u
            data.append((ell, D, r, units, a))
        all_pass = True
        maximum = 0
        for mask in range(1, 1 << len(F)):
            parts = sites(mask)
            J = 0
            for i in parts:
                J ^= data[i][3]
            edges = [F[i] for i in parts] + [(i, i + 1) for i in sites(J)]
            if not simple_circuit(edges):
                continue
            count["tested_circuits"] += 1
            k = len(parts)
            maximum = max(maximum, k)
            y = J.bit_count()
            ell, powers, r = (sum(data[i][j] for i in parts) for j in range(3))
            excess = sum(data[i][4] for i in parts)
            lower, upper = ell + y, 2 * ell + excess + y
            count["zero_excess"] += int(excess == 0)
            if not safe(lower, upper):
                all_pass = False
                continue
            D = below(lower)
            assert 0 < D - ell < y < 2 * r
            assert abs(D - powers) < r < k * L
            if k <= 2:
                assert D == powers and 2 * y >= 2 * r + k
                count["lower_ties"] += int(2 * y == 2 * r + k)
            else:
                count["passing_long_in_isolation"] += 1
        if maximum >= 3:
            count["systems_with_long_circuit"] += 1
        if all_pass:
            assert maximum <= 2
            count["admitted_systems"] += 1
            count["admitted_two"] += maximum == 2
    assert count["systems_with_long_circuit"] and count["admitted_two"]
    print("Path-core systems", dict(sorted(count.items())))


def main():
    cost = controls()
    split_words(cost)
    rng = Random(6415)
    path_core_test(rng)
    out = Counter()
    for t, reps in ((2, 1), (3, 9), (4, 18), (5, 20), (6, 18), (7, 7), (8, 3)):
        for trial in range(reps):
            r = {e: F(2 * rng.randrange(1, 130) + 1, 2) for e in all_pairs(t)}
            x, charge = solve(t, r)
            cost, routes, nodes = verify(t, r, x, charge)
            out["matrices"] += 1
            out["negative_leaf"] += min(charge.values()) < 0
            out["fractional_x"] += any(z.denominator > 1 for z in x.values())
            out["internal_cuts"] += sum(a.bit_count() > 1 for a in charge)
            check_matchings(t, cost, routes, nodes, out)
            check_orders(t, charge, rng, out)
    assert out["fractional_x"] and out["negative_leaf"] and out["strict_charge_increase"]
    print("Turn witnesses", dict(sorted(out.items())))


if __name__ == "__main__":
    assert __debug__
    main()
