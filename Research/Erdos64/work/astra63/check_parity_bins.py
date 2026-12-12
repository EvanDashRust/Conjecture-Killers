"""Why parity_gap.md needs the two-axis test inside an original bin.

On the path 0,...,8 put a private five-edge ear from 0 to 5 and chords
2--4 and 2--8. The only unequal spans are stabbed at 4 by right-end
greedy. The ear and 2--8 then cross between two new bins with saving -1.
This tests the geometric inference alone. The graph has low degrees.

For epsilon = 1/2 use eight bins of L sites each, L >= 11. Tails of
3L+1 and 5L-10 edges put the gadget inside the fourth bin. The tails
are forced in every terminal path and lie on no cycle, so the same
obstruction persists for arbitrarily long parity-maximal paths.
"""


def enumerate_routes(adj, start, end):
    """For end == start, list cycles once, rooted at their least vertex."""
    stack = [(start,)]
    while stack:
        route = stack.pop()
        for v in adj[route[-1]]:
            if v == end:
                if end != start or (len(route) >= 3 and route[1] < route[-1]):
                    yield route + (v,)
            elif v not in route and (end != start or v > start):
                stack.append(route + (v,))


def check(left, right):
    m = left + 8 + right
    spine = tuple(range(m + 1))
    a, b, x, c, d = (left + i for i in (0, 2, 4, 5, 8))
    ear = (a, m + 1, m + 2, m + 3, m + 4, c)
    passages = [ear, (b, x), (b, d)]
    adj = [set() for _ in range(m + 5)]
    for route in [spine, *passages]:
        for u, v in zip(route, route[1:]):
            adj[u].add(v)
            adj[v].add(u)

    paths = list(enumerate_routes(adj, 0, m))
    lengths = sorted(len(p) - 1 for p in paths)
    assert lengths == [left + right + k for k in (3, 7, 8, 8, 8, 9)]
    assert {k for k in lengths if (m - k) % 2 == 0} == {m}
    cycles = sorted(len(p) - 1 for v in range(len(adj))
                    for p in enumerate_routes(adj, v, v))
    assert cycles == [3, 6, 7, 9, 10, 11]
    assert all(k & (k - 1) for k in cycles)

    if left or right:
        L = (m + 1) // 8
        assert m + 1 == 8 * L and 3 * L <= a < d < 4 * L
    # There are no passages between distinct original bins.
    cuts = []
    for sign in (-1, 1):
        last = -1
        spans = [(p[-1], p[0]) for p in passages
                 if sign * (p[-1] - p[0] - (len(p) - 1)) > 0]
        for j, i in sorted(spans):
            if i > last:
                cuts.append(j)
                last = j
    assert cuts == [x] and a < b < x < c < d
    # Both [a,b] and [c,d] avoid the cut. Traversing the ear, then
    # c,...,b backwards, then b--d gives a physical path one edge longer.
    reversal = spine[:a] + ear + spine[c - 1:b - 1:-1] + spine[d:]
    saving = (b - a) + (d - c) - (len(ear) - 1) - 1
    assert reversal in paths and m - (len(reversal) - 1) == saving == -1
    print("m", m, "path lengths", lengths, "cycles", cycles,
          "cut", x, "crossing saving", saving)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check(0, 0)
    for L in (11, 32):
        check(3 * L + 1, 5 * L - 10)
