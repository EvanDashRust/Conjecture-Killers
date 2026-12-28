"""Finite tests for metric_exterior.md. Python >= 3.10, stdlib only.

Every labelled connected simple graph on 2..5 sites. Every minimum light
T-join (all even T), every root and both deterministic edge orders in the
contracted BFS. Every pair and attainable path-length threshold. No graph
minimum or dyadic hypothesis is used in either metric calculation.
"""

from collections import Counter, deque
from itertools import combinations


def matrix(n, E):
    adj = [[] for _ in range(n)]
    for i, (x, y) in enumerate(E):
        adj[x].append((y, i))
        adj[y].append((x, i))
    return adj


def distances(adj, root):
    out = [None] * len(adj)
    out[root] = 0
    queue = deque([root])
    while queue:
        x = queue.popleft()
        for y, _ in adj[x]:
            if out[y] is None:
                out[y] = out[x] + 1
                queue.append(y)
    return out


def path_lengths(adj, s, t):
    def visit(x, mask, depth):
        if x == t:
            yield depth
            return
        for y, _ in adj[x]:
            if not mask >> y & 1:
                yield from visit(y, mask | (1 << y), depth + 1)
    return sorted(set(visit(s, 1 << s, 0)))


def minimum_joins(E):
    """Return all minimizers for each boundary parity, including empty."""
    best = {}
    for sub in range(1 << len(E)):
        parity = 0
        for i, (x, y) in enumerate(E):
            if sub >> i & 1:
                parity ^= (1 << x) | (1 << y)
        k = sub.bit_count()
        if parity not in best or k < best[parity][0]:
            best[parity] = (k, [sub])
        elif k == best[parity][0]:
            best[parity][1].append(sub)
    return [m for _, masks in best.values() for m in masks]


def lift_bfs(n, E, join, root, reverse):
    names = list(range(n))
    tree = []
    for i, (x, y) in enumerate(E):
        if join >> i & 1:
            a, b = names[x], names[y]
            assert a != b
            names = [a if w == b else w for w in names]
            tree.append((x, y))
    adj = [[] for _ in range(n)]
    for x, y in (reversed(E) if reverse else E):
        if names[x] != names[y]:
            adj[names[x]].append((names[y], x, y))
            adj[names[y]].append((names[x], x, y))
    queue = deque([names[root]])
    seen = {names[root]}
    while queue:
        a = queue.popleft()
        for b, x, y in adj[a]:
            if b not in seen:
                tree.append((x, y))
                seen.add(b)
                queue.append(b)
    assert len(tree) == n - 1
    return matrix(n, tree)


def run_graph(n, E, out):
    adj = matrix(n, E)
    if None in distances(adj, 0):
        return
    out["graphs"] += 1
    d = [distances(adj, s) for s in range(n)]
    delta = max(map(max, d))
    for x, y in combinations(range(n), 2):
        prices = path_lengths(adj, x, y)
        for threshold in range(1, prices[-1] + 1):
            length = min(p for p in prices if p >= threshold)
            assert length <= 2 * threshold + 2 * delta + 1
            if threshold <= 2 * delta + 1:
                assert length <= 6 * delta + 3
            out["targets"] += 1
    for J in minimum_joins(E):
        out["minimum_joins"] += 1
        for root in range(n):
            for reverse in (False, True):
                T = lift_bfs(n, E, J, root, reverse)
                costs = distances(T, root)
                assert None not in costs
                assert all(costs[x] <= 3 * d[root][x] for x in range(n))
                out["forests"] += 1
                if any(costs[x] == 3 * d[root][x] for x in range(n) if x != root):
                    out["attain_three"] += 1


def named_controls():
    # C31, two adjacent contacts. Diameter and contact distance differ.
    ring = matrix(31, [(i, (i + 1) % 31) for i in range(31)])
    assert path_lengths(ring, 0, 1) == [1, 30]
    print("Adjacent contacts on C31: d=1, diameter=15, first length >=2 is 30")

    # Theta, one pure unit arm of length five, two arms comprising one
    # marked interval plus a unit tail of length one or four respectively.
    # F has two loops in the projection since the remainder is connected.
    arms = [(5, 5), (4 + 1, 9 + 1), (8 + 4, 17 + 4)]
    ranges = [(a + c, b + d) for (a, b), (c, d) in combinations(arms, 2)]
    powers = [1 << ((x - 1).bit_length() - 1) for x, y in ranges]
    assert all(p < x <= y < 2 * p for (x, y), p in zip(ranges, powers))
    assert powers == [8, 16, 16] and powers[0] + powers[1] != powers[2]
    print("Below threshold, theta bands", ranges, "have nonadditive powers", powers)


def main():
    out = Counter()
    for n in range(2, 6):
        E = list(combinations(range(n), 2))
        for k in range(n - 1, len(E) + 1):
            for S in combinations(E, k):
                run_graph(n, S, out)
    assert out["graphs"] == 1 + 4 + 38 + 728
    assert out["attain_three"] > 0
    print("Connected labelled graphs on 2..5 sites")
    for name in sorted(out):
        print(name, "=", out[name])
    named_controls()


if __name__ == "__main__":
    main()
