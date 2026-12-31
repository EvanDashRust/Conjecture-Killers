"""Independent bounded part of the chorded-port test.

Take lengths from a weighted two-vertex multigraph or K4.  Enumerate
legal markings directly as independent sets.  No graph or SAT package
is used.  See chord_quota_audit.md for circumference at least 22.
"""

from collections import Counter
from itertools import combinations, permutations


def gap_lists(cap, slots):
    """One representative per dihedral orbit, with all gaps >= 2."""
    def generate(g, room):
        left = slots - len(g)
        if not left:
            if g == min(h[i:] + h[:i]
                        for h in (g, g[::-1]) for i in range(slots)):
                yield g
            return
        for a in range(2, room - 2 * (left - 1) + 1):
            yield from generate(g + (a,), room - a)

    for g in generate((), cap):
        lengths = {sum(g)}
        if slots == 2:
            lengths.update(a + 1 for a in g)
        else:
            p, q, r, s = g
            lengths.update((1+p+q, 1+q+r, 1+r+s, 1+s+p, 2+p+r, 2+q+s))
        if not lengths & {4, 8, 16}:
            yield g


def prices(g, x, y):
    """All simple prices from ports counted clockwise within their gaps."""
    (j, a), (k, b) = x, y
    if len(g) == 2:
        if j == k:
            w = abs(a - b)
            return {w, g[j] - w + 1, sum(g) - w}
        b = g[k] - b  # common origin on the two opposite circular arcs
        return {a+b, sum(g)-a-b, a+1+g[k]-b, g[j]-a+1+b}

    # The corners give a K4.  The middle of a path exiting both port
    # gaps omits those edges entirely, even if a corner is shared.
    wt = {(e, (e+1) % 4): g[e] for e in range(4) if e not in {j, k}}
    wt.update({(0, 2): 1, (1, 3): 1})
    wt.update({(v, u): c for (u, v), c in wt.items()})

    def between(u, v):
        if u == v:
            yield 0
            return
        for z in range(3):
            for middle in permutations(set(range(4)) - {u, v}, z):
                route = (u,) + middle + (v,)
                edges = tuple(zip(route, route[1:]))
                if all(e in wt for e in edges):
                    yield sum(wt[e] for e in edges)

    if j == k:
        w = abs(a - b)
        return {w} | {g[j] - w + c for c in between(j, (j+1) % 4)}
    return {l+r+c
            for u, l in [(j, a), ((j+1) % 4, g[j]-a)]
            for v, r in [(k, b), ((k+1) % 4, g[k]-b)]
            for c in between(u, v)}


def arity(costs):
    sums = {0}
    for b in range(1, 5):
        sums = {x+y for x in costs for y in sums}
        if any(x+2 in sums for x in sums):
            return b
    return 5  # no required relation through arity four


def independent_sets(neighbors, available):
    """Each output is the bitmask of marked ports."""
    if not available:
        yield 0
        return
    bit = available & -available
    i = bit.bit_length()-1
    rest = available ^ bit
    yield from independent_sets(neighbors, rest)
    for subset in independent_sets(neighbors, rest & ~neighbors[i]):
        yield bit | subset


def scan(g, forbid):
    ports = [(j, a) for j in range(len(g)) for a in range(1, g[j])]
    neighbors = [0] * len(ports)
    lower = {(2, 4): 0, (4, 5): 1, (4, 9): 1}.get(g, 3)
    options = []
    for i, j in combinations(range(len(ports)), 2):
        costs = prices(g, ports[i], ports[j])
        if costs & forbid:
            neighbors[i] |= 1 << j
            neighbors[j] |= 1 << i
        if costs & {2, 6} and max(costs) - 2*min(costs) >= lower:
            b = arity(costs)
            if b <= 4:
                options.append((b, (1 << i) | (1 << j)))
    options.sort()
    worst, number = 0, 0
    for marked in independent_sets(neighbors, (1 << len(ports))-1):
        number += 1
        best = next((b for b, pair in options if not pair & marked), 5)
        worst = max(worst, best)
    return worst, number


if __name__ == "__main__":
    for slots, count in ((2, 49), (4, 149)):
        cases = sorted(gap_lists(21, slots))
        assert len(cases) == count
        for extra in (True, False):
            forbid = {2, 6, 14} if extra else {2, 6}
            output = {g: scan(g, forbid) for g in cases}
            exceptional = {g: b for g, (b, _) in output.items() if b > 2}
            print("chords", slots//2, "forbidden", sorted(forbid))
            print("gap lists", len(cases),
                  "legal markings", sum(n for _, n in output.values()))
            print("worst arity counts",
                  dict(sorted(Counter(b for b, _ in output.values()).items())))
            print("arity above two", exceptional)
            if extra:
                assert all(b <= 4 for b, _ in output.values())
                assert exceptional == ({
                    (4, 10): 4, (5, 6): 3, (5, 8): 3,
                    (6, 11): 3, (6, 12): 4} if slots == 2 else {})
            else:
                bad = [g for g, (b, _) in output.items() if b > 4]
                assert bad == ([(6, 11)] if slots == 2 else [])
