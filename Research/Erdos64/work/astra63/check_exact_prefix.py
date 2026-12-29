"""Finite independent enumeration for exact_prefix_packing.md. Python 3.10+."""
from functools import lru_cache
from itertools import combinations_with_replacement


# One network is a tuple of factors. None is a unit edge. A parallel
# factor holds the two networks after omission of their two leads.
@lru_cache(None)
def networks(d):
    if d == 0:
        return ((),)
    result = [(None,)+z for z in networks(d-1)]
    for r in range(3, d+1):
        for a, b in combinations_with_replacement(networks(r-2), 2):
            result.extend(((a, b),)+z for z in networks(d-r))
    return tuple(result)


def build(row):
    adj = []

    def new():
        adj.append(set())
        return len(adj)-1

    def series(row, i, j):
        for k, factor in enumerate(row):
            e = j if k == len(row)-1 else new()
            if factor is None:
                assert i != e and e not in adj[i]
                adj[i].add(e)
                adj[e].add(i)
            else:
                for branch in factor:
                    series((None,)+branch+(None,), i, e)
            i = e
    series(row, new(), new())
    return adj


def check(row, d):
    adj = build(row)
    height = 0
    cycles = set()
    routes = 0

    def walk(start, v, mask):
        nonlocal routes, height
        n = mask.bit_count()
        if start in (0, 1):
            height = max(height, n-1)
            if v == 1-start:
                assert n-1 == d
                routes += 1
        if n >= 3 and start in adj[v]:
            cycles.add(mask)
        for y in adj[v]:
            if (start in (0, 1) or y >= start) and not (mask >> y) & 1:
                walk(start, y, mask | (1 << y))
    for x in range(len(adj)):
        walk(x, x, 1 << x)
    assert routes >= 2

    for u in range(1, d+2):
        lower = height-d-u*(u-1)//2
        if lower <= 0:
            continue
        # Compute exactly by subsets of sites reachable as disjoint unions.
        ok = {0}
        for mask in cycles:
            if mask.bit_count() >= 2*u:
                ok.update({old | mask for old in ok if old & mask == 0})
        assert max(x.bit_count() for x in ok) >= lower
    return routes, len(cycles), height, len(adj)

print("length networks oriented_paths cycle_sets peak_prefix largest_order")
for length in range(1, 10):
    totals = [check(z, length) for z in networks(length)]
    print(length, len(totals), *(sum(r[i] for r in totals) for i in (0, 1)),
          *(max(r[i] for r in totals) for i in (2, 3)))
