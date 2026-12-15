"""Physical exhaustive replay for one two-block rung control."""

from math import gcd
from functools import reduce

from four_port_obstruction import cyc, graph, linkages


def check(m):
    assert m >= 3
    threshold = 1 << (8 * m - 1).bit_length()
    p = list(range(2 * m))
    y = [0]
    for i in range(1, 2 * m):
        y.append(y[-1] + (threshold if i == m else 3))
    q = list(range(2 * m, 2 * m + y[-1] + 1))
    rank = [*reversed(range(m)), *reversed(range(m, 2 * m))]
    edges = list(zip(p, p[1:])) + list(zip(q, q[1:]))
    edges += [(p[i], q[y[j]]) for i, j in enumerate(rank)]
    g = graph(len(p) + len(q), edges)
    straight = ((p[0], p[-1]), (q[0], q[-1]))
    _, _, pairs = linkages(g, [*straight[0], *straight[1]])[straight]
    totals = {len(left) + len(right) - 2 for left, right in pairs}
    top = len(p) + len(q) - 2
    assert totals == {top} | {
        top + 4 - 4 * (a + b) for a in range(1, m) for b in range(1, m)
    }
    difference_gcd = reduce(gcd, (top - length for length in totals))
    assert difference_gcd == 4
    lengths = sorted({len(cycle) for cycle in cyc(g)})
    assert all(k & (k - 1) for k in lengths)
    print(f"m={m}, vertices={len(g)}, bivalents={sum(len(nb) == 2 for nb in g)}")
    print("straight joint totals", sorted(totals), "gcd", difference_gcd)
    print("physical simple-cycle lengths", lengths)


if __name__ == "__main__":
    check(3)
