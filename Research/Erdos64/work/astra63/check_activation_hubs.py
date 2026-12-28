"""Finite controls for activation_hubs.md and logical_activation.md."""

from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def submasks(mask):
    a = mask
    while a:
        yield a
        a = (a - 1) & mask


def bits(mask):
    while mask:
        z = mask & -mask
        yield z
        mask ^= z


def check_ownership(n=6, k=2):
    """All simple graphs with <=k later neighbors in a fixed order.

    Enumerate every split of two nonempty sets with the required cross
    adjacencies. A repeated hub label may occur on both sides.
    """
    rows = []
    for x in range(n):
        later = [1 << i for i in range(x + 1, n)]
        rows.append([sum(s) for j in range(k + 1) for s in combinations(later, j)])
    full = (1 << n) - 1
    out = Counter()
    largest = 0
    for order in product(*rows):
        out["graphs"] += 1
        adj = {1 << i: order[i] | (1 << i) for i in range(n)}
        for i, mask in enumerate(order):
            for z in bits(mask):
                adj[z] |= 1 << i
        groups = set()
        owners = defaultdict(set)
        for A in submasks(full):
            y = A & -A
            # If a label occurs on both sides, a loop is not required.
            allowed = full & ~(y - 1)
            for x in bits(A):
                allowed &= adj[x]
            for B in submasks(allowed):
                if (A | B).bit_count() == 1:
                    continue
                out["splits"] += 1
                out["overlap"] += bool(A & B)
                c = B & -B
                S = B | (A & ~(c - 1))
                assert not B & ~(y | order[y.bit_length() - 1])
                assert not S & ~(B | order[c.bit_length() - 1])
                assert S.bit_count() <= 2 * k + 1
                groups.add((B, S))
                for x in bits(A & ~S):
                    assert x < c
                    assert c & adj[x]
                    assert not B & ~order[x.bit_length() - 1]
                    owners[x].add((B, S))
        assert len(groups) <= n * (1 << (2 * k + 1))
        for sets in owners.values():
            assert len(sets) <= 1 << (2 * k)
            largest = max(largest, len(sets))
    print("Ordered hub graphs", out["graphs"])
    print("Eligible oriented splits", out["splits"], "overlapping", out["overlap"])
    print("Largest ordinary membership count", largest, "bound", 1 << (2 * k))


def check_cell_trees(trials=3000):
    """Exhaustive simple paths in sampled small labelled cells."""
    rnd = Random(909367)
    outcome = Counter()
    for _ in range(trials):
        n = rnd.randrange(1, 8)
        inside = {(rnd.randrange(i), i) for i in range(1, n)}
        for x, y in combinations(range(n), 2):
            if rnd.random() < 0.14:
                inside.add((x, y))
        # Distinct leaves for each external incidence, including repeated labels.
        labels = {}
        edges = sorted(inside)
        for u in range(n, n + rnd.randrange(2, 8)):
            labels[u] = rnd.randrange(4)
            edges.append((rnd.randrange(n), u))
        if rnd.randrange(2):
            labels[rnd.randrange(n)] = 4
        if len(set(labels.values())) < 2:
            continue
        G = defaultdict(list)
        for i, (x, y) in enumerate(edges):
            G[x].append((y, i))
            G[y].append((x, i))

        def paths(s, t, used=0, mask=0):
            if s == t:
                yield mask
                return
            for y, i in G[s]:
                if not used >> y & 1:
                    yield from paths(y, t, used | (1 << s), mask | (1 << i))

        through = defaultdict(int)
        hull = 0
        for x, y in combinations(labels, 2):
            for mask in paths(x, y):
                hull |= mask
                if labels[x] != labels[y]:
                    through[labels[x]] |= mask
                    through[labels[y]] |= mask
        # For every possible marked edge, passage from every desired label
        # exists whenever the edge appears in the terminal hull.
        assert all(through[z] == hull for z in labels.values())
        outcome["tested"] += 1
        if hull != (1 << len(edges)) - 1:
            outcome["pendant"] += 1
        if len(labels) > len(set(labels.values())):
            outcome["repeated"] += 1
    print("Cells", outcome["tested"], "with pendant edges", outcome["pendant"],
          "with repeated labels", outcome["repeated"])


def check_spokes():
    def ok(x, y, d):
        # [x,2*x+1], [y,2*y+1], connector length d.
        low = x + y + d
        high = 2 * (x + y) + 2 + d
        return high < 1 << (low - 1).bit_length()

    positions = [0, -6, 20, 26]
    for j in range(8, 41):
        p = 1 << j
        prices = [p - r for r in (2, 3, 14)]
        for x, y in combinations(range(3), 2):
            assert ok(prices[x], prices[y], abs(positions[x] - positions[y]))
        for extra in range(64, 8193):
            assert not all(ok(prices[i], extra, abs(positions[i] - positions[3]))
                           for i in (1, 2))
    print("Three-spoke examples pass all pairs at scales 2^8..2^40")
    print("Fourth prices 64..8192 all fail a required pair")

    # The most adversarial allowable connector costs have their short
    # pairs cost J*a and their far pairs cost only 2*J*(a+M)+1.
    count = 0
    for J in range(1, 13):
        for M in range(1, 11):
            for a in range(1, 25):
                near = J * a
                far = 2 * J * (a + M) + 1
                assert 2 * (far - 2 * J * M) > 4 * near
                count += 1
    print("Scaled near/far boundary comparisons", count)


if __name__ == "__main__":
    check_ownership()
    check_cell_trees()
    check_spokes()
