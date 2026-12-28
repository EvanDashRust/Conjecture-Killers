"""Independent finite controls for component_offsets.md and damaged_offsets.md.

Standard library only. Work with edge masks (one bit per distinct edge).
For each fixture the cut packing LP has unit costs. We solve it exactly
and compare against upper-turn costs computed from actual simple circuits,
without constructing the blockwise charging certificate in the proofs.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Rat
from functools import lru_cache
from itertools import combinations
from random import Random


def bits(mask):
    while mask:
        b = mask & -mask
        yield b
        mask ^= b


def graph(edges):
    return {1 << j: (u, v) for j, (u, v) in enumerate(edges)}


def vertices(E):
    return set(x for edge in E.values() for x in edge)


def components(V, E, use):
    left = set(V)
    adj = {x: [] for x in V}
    for bit in bits(use):
        a, b = E[bit]
        adj[a].append(b)
        adj[b].append(a)
    parts = []
    while left:
        stack = [left.pop()]
        part = set(stack)
        for x in stack:
            for y in adj[x]:
                if y in left:
                    left.remove(y)
                    part.add(y)
                    stack.append(y)
        parts.append(part)
    return parts


def connected_without(V, E, use, x):
    use = sum(b for b in bits(use) if x not in E[b])
    return len(components(V - {x}, E, use)) == 1


def cycles(V, E):
    """Simple circuits including loops and two distinct parallel edges."""
    adj = {v: [] for v in V}
    for b, (x, y) in E.items():
        adj[x].append((b, y))
        adj[y].append((b, x))
    out = set()

    def visit(start, x, vs, es):
        for b, y in adj[x]:
            if es & b or y < start:
                continue
            if y == start:
                out.add(es | b)
            elif y not in vs:
                visit(start, y, vs | {y}, es | b)

    for v in V:
        visit(v, v, {v}, 0)
    return sorted(out)


def blocks(E, circs):
    groups = list(E)
    for cycle in circs:
        touched = [g for g in groups if g & cycle]
        groups = [g for g in groups if not (g & cycle)] + [sum(touched)]
    return groups


def cuts(V, E):
    """All nonempty proper cuts once, including sizes above two."""
    base = min(V)
    others = sorted(V - {base})
    for subset in range(1, 1 << len(others)):
        S = {v for i, v in enumerate(others) if subset >> i & 1}
        cross = sum(b for b, (x, y) in E.items() if (x in S) != (y in S))
        yield cross, S


@lru_cache(None)
def fractional_packing(columns):
    """max sum(lambda) for sum(lambda_j: row in column_j) <= 1.

    Bland simplex with rational operations. Initial basis is all slacks.
    We verify primal feasibility, dual feasibility and equality at exit.
    """
    if not columns:
        return Rat(0)
    assert all(columns)
    rows = list(bits(block_union(columns)))
    n, m = len(rows), len(columns)
    table = [[Rat(bool(x & h)) for x in columns] +
             [Rat(i == k) for k in range(n)] + [Rat(1)]
             for i, h in enumerate(rows)]
    table.append([Rat(-1)] * m + [Rat(0)] * (n + 1))
    basis = list(range(m, m + n))
    while True:
        col = next((j for j, x in enumerate(table[-1][:-1]) if x < 0), None)
        if col is None:
            break
        r = min((table[i][-1] / table[i][col], basis[i], i)
                for i in range(n) if table[i][col] > 0)[2]
        div = table[r][col]
        table[r] = [x / div for x in table[r]]
        for i in range(n + 1):
            if i == r or table[i][col] == 0:
                continue
            c = table[i][col]
            table[i] = [x - c * z for x, z in zip(table[i], table[r])]
        basis[r] = col
    p = [Rat(0)] * m
    for i, j in enumerate(basis):
        if j < m:
            p[j] = table[i][-1]
    d = table[-1][m:m + n]
    assert min(p + d) >= 0
    assert all(sum(p[j] for j, c in enumerate(columns) if h & c) <= 1
               for h in rows)
    assert all(sum(d[i] for i, h in enumerate(rows) if h & c) >= 1
               for c in columns)
    assert sum(p) == sum(d) == table[-1][-1]
    return sum(p)


def block_union(masks):
    union = 0
    for mask in masks:
        union |= mask
    return union


def minimal_columns(raw):
    kept = []
    for col in sorted(raw, key=lambda x: (x.bit_count(), x)):
        if not any(u & col == u for u in kept):
            kept.append(col)
    return tuple(kept)


def cycle_cover(Q, circuits):
    """Twice the mean of a deterministic circuit decomposition."""
    even = {0}
    for c in circuits:
        even.update([x ^ c for x in even])
    freq = Counter()
    for a in even:
        while a:
            c = next(c for c in circuits if c & a == c)
            freq[c] += 1
            a ^= c
    loads = {c: Rat(2 * freq[c], len(even)) for c in circuits}
    assert all(sum(w for c, w in loads.items() if e & c) == 1 for e in Q)
    return loads


def count_removable(Q, groups):
    total = dsum = 0
    removable = set()
    for g in groups:
        U = {x for e in bits(g) for x in Q[e]}
        deg = Counter(x for e in bits(g) for x in Q[e])
        d = sum(deg[x] <= 2 for x in U)
        dsum += d
        r = 0
        if len(U) == 2 and g.bit_count() >= 3:
            r = g.bit_count()
            removable.update(bits(g))
        elif len(U) >= 3:
            selected = {e for e in bits(g)
                        if all(connected_without(U, Q, g ^ e, x) for x in U)}
            r = len(selected)
            removable.update(selected)
        assert g.bit_count() <= len(U) + d + 3 * r
        total += r
    return total, dsum, removable



def inspect_partners(E, V, Z, F, Q, groups, mixed, label, removable):
    """Exercise the actual isolation sets, including nesting."""
    which = {j: g for g in groups for j in bits(g)}
    gcount = Counter(i for g in groups for i in {x for j in bits(g) for x in Q[j]})
    chosen = defaultdict(list)
    L = sum(E) ^ F
    for J, _ in mixed:
        f = max(bits(J & L), key=lambda x: gcount[label[E[x][0]]])
        i = label[E[f][0]]
        pieces = components(V, E, L ^ f)
        for e in bits(J & F):
            if e not in removable:
                continue
            assert i in Q[e]
            x = next(t for t in E[e] if label[t] == i)
            side = next(p for p in pieces if x in p)
            for h in groups:
                ends = [t for j in bits(h) for t in E[j] if label[t] == i]
                inside = sum(t in side for t in ends)
                if h == which[e]:
                    assert inside == 1 and len(ends) >= 3
                else:
                    assert inside in (0, len(ends))
            assert side & Z or any(j != e and x in side for j in Q for x in E[j])
            chosen[i].append((side, which[e]))
    nested = 0
    for i, sets in chosen.items():
        local = {x for x in V if label[x] == i}
        assert len(sets) <= 3 * gcount[i] + len(Z & local)
        assert gcount[i] > 1 or Z & local
        for (a, j), (b, k) in combinations(sets, 2):
            assert a != b
            if j == k:
                assert not (a & b)
            if a < b or b < a:
                nested += 1
    return nested


def light_blocks(V, E, F, Z, circuits):
    """Directly verify each needed two-exit detour estimate.

    This deliberately avoids any numerical assumption on N.
    """
    L = sum(E) ^ F
    edge_set = {b: E[b] for b in bits(L)}
    groups = blocks(edge_set, [c for c in circuits if not c & F])
    sockets = {x for f in bits(F) for x in E[f]}
    paid = 0
    for K in groups:
        if K.bit_count() == 1:
            continue
        U = {x for f in bits(K) for x in E[f]}
        branches = components(V, E, L ^ K)
        exits = sorted(x for x in U if any(x in b and b & sockets for b in branches))
        assert len(exits) >= 2
        if len(exits) == 2:
            x, y = exits
            added = 1 << len(E)
            sub = {e: E[e] for e in bits(K)}
            sub[added] = (x, y)
            lengths = [c.bit_count() - 1 for c in cycles(U, sub) if c & added]
            g = len((U - set(exits)) & Z)
            assert max(lengths) >= 2 * min(lengths) + 1 - 3 * g // 2
            paid += not g
    return paid


def run_fixture(name, edges, marks, masks=None, sample=0, topology_only=False):
    E = graph(edges)
    V = vertices(E)
    Z = set(marks)
    assert len({frozenset(edge) for edge in edges}) == len(edges)
    assert all(x != y for x, y in edges)
    assert all(connected_without(V, E, sum(E), x) for x in V)
    assert all(x in Z or sum(x in e for e in edges) >= 3 for x in V)
    cut_list = list(cuts(V, E))
    circs = cycles(V, E)
    dyadic = [c for c in circs if c.bit_count() >= 4
              and c.bit_count() & (c.bit_count() - 1) == 0]
    signatures = defaultdict(int)
    for e in E:
        signatures[tuple(c for c in circs if c & e)] |= e
    classes = [(j, components(V, E, sum(E) ^ j))
               for j in signatures.values() if j.bit_count() >= 2]
    if masks is None:
        masks = [x for x in range(1, sum(E) + 1) if x.bit_count() <= 8]
        if sample and len(masks) > sample:
            masks = Random(8123).sample(masks, sample)
    result = Counter()
    for F in masks:
        if not topology_only and any(not c & F for c in dyadic):
            continue
        terminals = {x for f in bits(F) for x in E[f]}
        if any(C.bit_count() <= 2 and S & terminals and terminals - S
               and (not S & Z or not Z - S) for C, S in cut_list):
            continue
        paid = light_blocks(V, E, F, Z, circs)
        m, z = F.bit_count(), len(Z)
        parts = components(V, E, sum(E) ^ F)
        label = {x: i for i, p in enumerate(parts) for x in p}
        Q = {e: tuple(label[x] for x in E[e]) for e in bits(F)}
        q = len(parts)
        qcycles = cycles(set(range(q)), Q)
        groups = blocks(Q, qcycles)
        p = len(groups)
        cover = cycle_cover(Q, qcycles)
        assert sum(cover.values()) >= p
        longest = defaultdict(int)
        for c in circs:
            if c & F:
                longest[c & F] = max(longest[c & F], (c & ~F).bit_count())
        assert all(c in longest for c in qcycles)
        B = sum(w * longest[c] for c, w in cover.items())

        mixed = [(J, P) for J, P in classes if J & F and J & ~F]
        h = len(mixed)
        bstar = sum((J & ~F).bit_count() for J, P in mixed)
        s = [sum(bool(shore & Z) for shore in P) for J, P in mixed]
        assert all(k >= 2 for k in s)
        assert sum(k - 2 for k in s) <= max(z - 2, 0)
        assert paid >= sum(len(P) for J, P in mixed) - sum(s)
        assert bstar - paid <= h + max(0, z - 2)
        raw = {C & ~F for C, S in cut_list if (C & F).bit_count() == 1}
        optimum = fractional_packing(minimal_columns(raw))
        assert 2 * optimum <= B + bstar - paid + Rat(3 * z, 2)
        assert 2 * optimum <= B + h + Rat(5 * z, 2)
        if z <= 2 and m >= 2:
            assert 2 * optimum <= B + m
        if q > 1:
            r, dsum, removable = count_removable(Q, groups)
            nested = inspect_partners(E, V, Z, F, Q, groups, mixed, label, removable)
            result["nested"] += bool(nested)
            assert 3 * q <= 2 * m + z
            assert dsum <= z + 2 * (p - 1)
            assert r <= m - h + 6 * p + 4 * z
            assert m <= 63 * p + 9 * (m - h) + 40 * z
        result["tested"] += 1
        result["split"] += q > 1
        result["nonintegral"] += optimum.denominator > 1
        result["multi"] += p > 1
        result["repeat"] += bstar > h
        result["credit"] += paid and bstar > h
        result["tied"] += 2 * optimum == B + m + sum(cover.values())
    assert result["tested"]
    print(name, " ".join(f"{k}={result[k]}" for k in sorted(result)))
    return result


def ring(n, start=0):
    return [(start + i, start + (i + 1) % n) for i in range(n)]


def one_link_equality():
    # Two copies at the strictness boundary, sharing one mark.
    # The k-fold calculation is in the hand proof.
    first = ring(6) + [(0, 2), (1, 4)]
    shift = {0: 6, 1: 7, 2: 8, 3: 5, 4: 9, 5: 10}
    E = graph(first + [(shift[u], shift[v]) for u, v in first])
    F = (1 << 7) + (1 << 15)
    V = vertices(E)
    assert all((3 in S) != (10 in S) for cut, S in cuts(V, E)
               if cut.bit_count() <= 2)
    circs = cycles(V, E)
    for e in bits(F):
        lengths = {(c ^ e).bit_count() for c in circs if c & e}
        assert (min(lengths), max(lengths)) == (3, 4)
    assert all((c & F).bit_count() <= 1 for c in circs)
    assert {c.bit_count() for c in circs if not c & F} == {3, 5, 6}
    print("Two linked copies of the weak equality example pass at r=3")


def main():
    total = Counter()
    prism = ring(3) + ring(3, 3) + [(1, 4), (2, 5)]
    cross = [(x, y) for x in range(3) for y in range(3, 6)]
    wheel = ring(7) + [(7, i) for i in range(7)]
    cube = ring(4) + ring(4, 4) + [(i, i + 4) for i in range(1, 4)]
    clustered = ring(4) + ring(4, 4) + [(i, i + 4) for i in range(3)]
    for name, E, marks, n in [
        ("K4", list(combinations(range(4), 2)), set(), 0),
        ("prism-minus", prism, {0, 3}, 0),
        ("bipartite-minus", cross[1:], {0, 3}, 0),
        ("wheel", wheel, set(), 450),
        ("cube-minus", cube, {0, 4}, 600),
        ("cycle-9", ring(9), set(range(9)), 0),
        ("cube-marked", clustered, {0, 2, 3, 4, 7}, 350),
    ]:
        total.update(run_fixture(name, E, marks, sample=n))

    # Replace one rung by two dense nonbridge cells in series. K4 contains
    # a 4-cycle; this is only a topology/charging fixture. The exact local
    # inequality needed in each inserted cell is checked by enumeration.
    expanded = prism[:-1] + [(2, 6), (7, 10), (11, 5)]
    for start in (6, 10):
        expanded += list(combinations(range(start, start + 4), 2))
    total.update(run_fixture("abstract-cells", expanded, {0, 3},
                             [(1 << 6) | f for f in (0, 1, 3, 5, 9)],
                             topology_only=True))
    # Three triples meeting the common component. The first two heavy
    # edges of each group attach on one side of a tree split, while the
    # third is the sole edge of its group across the cut. Some resulting
    # isolation sets contain entire later groups.
    chain = [(i, i + 1) for i in range(5)]
    triples = []
    for j in range(3):
        x = 6 + 3 * j
        chain += [(x, x + 1), (x + 1, x + 2)]
        left, right = max(0, 2 * j - 1), min(5, 2 * j + 2)
        triples += [(left, x), (left, x + 1), (right, x + 2)]
    heavy = ((1 << len(triples)) - 1) << len(chain)
    total.update(run_fixture("nested", chain + triples, set(range(15)), [heavy]))
    assert total["nested"]
    print("Total", " ".join(f"{k}={v}" for k, v in total.items()))
    assert total["credit"] >= 1
    one_link_equality()


if __name__ == "__main__":
    main()
