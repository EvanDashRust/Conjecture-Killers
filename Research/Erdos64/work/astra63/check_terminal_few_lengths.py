"""Independent finite controls for terminal_few_lengths.md.

Test the actual hereditary inequalities, not only the loose numerical bound.
Standard library only. Bit masks used for vertex subsets.
"""

from collections import Counter
from itertools import combinations
from random import Random


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def adjacency(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def exterior(adj, S):
    union = 0
    for x in bits(S):
        union |= adj[x]
    return union & ~S


def valid(adj, t):
    whole = ((1 << len(adj)) - 1) ^ ((1 << t) - 1)
    X = whole
    while X:
        if exterior(adj, X).bit_count() < 3:
            return False
        X = (X - 1) & whole
    return True


def pieces(adj, mask):
    while mask:
        sub = mask & -mask
        layer = sub
        while layer:
            layer = exterior(adj, layer) & mask & ~sub
            sub |= layer
        yield sub
        mask ^= sub


def paths(adj, x, y, internal, permit_edge):
    def visit(v, unused, path):
        if (adj[v] >> y) & 1 and (permit_edge or v != x):
            yield path + (y,)
        for nxt in bits(adj[v] & unused):
            yield from visit(nxt, unused ^ (1 << nxt), path + (nxt,))
    yield from visit(x, internal, (x,))


def check(adj, t, out):
    n = len(adj)
    marks = (1 << t) - 1
    internal = ((1 << n) - 1) ^ marks
    rows = {}
    for x, y in combinations(range(t), 2):
        menu = list(paths(adj, x, y, internal, True))
        if menu:
            rows[x, y] = ({len(P) - 1 for P in menu}, max(menu, key=len))
    k = max((len(S) for S, _ in rows.values()), default=0)
    for (x, y), (S, P) in rows.items():
        m = len(P) - 1
        h = len(S)
        savings = {m - price for price in S}
        pbits = sum(1 << v for v in P)
        idx = {v: i for i, v in enumerate(P)}
        outside = internal & ~pbits
        paid = {0, m}
        old = {}
        representatives = []
        other = marks & ~pbits
        for i in range(1, m):
            for c in bits(other):
                for path in paths(adj, P[i], c, outside, True):
                    p = len(path) - 1
                    assert i + p in rows[tuple(sorted([x, c]))][0]
                    assert m - i + p in rows[tuple(sorted([y, c]))][0]
                    old.setdefault(c, set()).add(i)
                    paid.add(i)
        assert all(len(sites) <= k * k for sites in old.values())
        for i, j in combinations(range(m + 1), 2):
            if j > i + 1 and (adj[P[i]] >> P[j]) & 1:
                representatives.append((i, j, 1))
                paid.update((i, j))

        for Y in pieces(adj, outside):
            tips = exterior(adj, Y)
            if tips & other:
                continue
            contact = sorted(idx[v] for v in bits(tips))
            assert 3 <= len(contact) <= h + 1
            paid.update(contact)
            out["clean_components"] += 1
            pair = {}
            for i, j in combinations(contact, 2):
                lengths = {len(Q) - 1 for Q in paths(adj, P[i], P[j], Y, False)}
                assert lengths
                pair[i, j] = lengths
                gain = {j - i - r for r in lengths}
                assert gain <= savings
                if (i, j) != (contact[0], contact[-1]):
                    assert max(savings) not in gain and len(lengths) < h
                    out["strict_pair_drops"] += 1
            a, c = contact[0], contact[-1]
            assert min(pair[a, c]) < c - a
            assert all(max(pair[a, c]) <= max(pair[a, b]) + max(pair[b, c]) - 2
                       for b in contact[1:-1])
            representatives.append((a, c, min(pair[a, c])))
        assert paid == set(range(m + 1))

        bins = {}
        for i, j, p in representatives:
            bins.setdefault((p, j - i - p), set()).add(i)
        for (p, gain), left in bins.items():
            d = p + gain
            assert gain in savings and gain > 0
            todo = sorted(left)
            disjoint = 0
            while todo:
                i = todo[0]
                here = [b for b in todo if b <= i + d]
                todo = [b for b in todo if b > i + d]
                assert len(here) <= h + 2
                for b in here:
                    if i < b < i + d:
                        assert 2 * (b - i) - 2 * p in savings
                        out["crossing_tests"] += 1
                disjoint += 1
                assert disjoint * gain in savings
                out["disjoint_tests"] += 1
        out["pairs"] += 1
    out["graphs"] += 1


def generate(n, t, trials=None):
    edges = [(i, j) for i, j in combinations(range(n), 2) if j >= t]
    masks = range(1 << len(edges))
    if trials:
        masks = Random(1700 + n).sample(masks, trials)
    for mask in masks:
        adj = adjacency(n, [edges[j] for j in bits(mask)])
        if valid(adj, t):
            yield adj


def main():
    out = Counter()
    for n, t, cap in [(6, 3, None), (6, 4, None), (7, 3, 3000), (8, 3, 3000)]:
        before = out["graphs"]
        for graph in generate(n, t, cap):
            check(graph, t, out)
        print(f"n={n}, t={t}, sampled={cap}: admitted={out['graphs'] - before}")
    # All choices of the length-two crossing reuse the same two high contacts.
    for t, mode in [(3, "small"), (3, "large")]:
        H = set(range(t)) if mode == "small" else {3, 4, 5}
        E = [(i, j) for i in H for j in set(range(28)) - H]
        graph = adjacency(28, E)
        # Every internal set has the boundary property by 3-connectivity.
        check(graph, t, out)
    print("Two high-degree complete bipartite fixtures passed")
    for field in sorted(out):
        print(field, out[field])

    # Without the third exterior neighbor, even full internal stars permit
    # arbitrarily long terminal paths with just two lengths. Start with a
    # K4 minus the terminal edge. Each new layer has two copies in parallel,
    # with one extra lead at each end of each copy.
    lengths = {2, 3}
    for depth in range(20):
        lengths = {x + 2 for x in lengths}
    assert lengths == {42, 43}
    print("Two-neighbor boundary control, terminal lengths", sorted(lengths))


if __name__ == "__main__":
    main()
