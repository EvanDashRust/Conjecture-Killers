"""Finite controls for packing_circuit_cost.md and packing_local_prices.md.

Run with python -B check_packing_cost.py. Standard library only.
"""
from itertools import combinations


def union(intervals):
    return {i for u, v in intervals for i in range(u, v)}


def segment_covers():
    possible = list(combinations(range(6), 2))
    cases = depth_two = 0
    for bits in range(1 << len(possible)):
        spans = [pair for j, pair in enumerate(possible) if bits >> j & 1]
        if len(union(spans)) != 5:
            continue
        first = max(v for u, v in spans if u == 0)
        last = min(u for u, v in spans if v == 5)
        ends = [(0, first), (last, 5)]
        interior = [(u, v) for u, v in spans if 0 < u < v < 5]
        assert len(union(ends + interior)) == 5
        for e in list(interior):
            if len(union(ends + [f for f in interior if f != e])) == 5:
                interior.remove(e)
        colors = [[], []]
        for u, v in sorted(interior):
            use = next(c for c in colors if not c or c[-1][1] <= u)
            use.append((u, v))
        assert len(union(ends + colors[0] + colors[1])) == 5
        if colors[1]:
            depth_two += 1
        cases += 1
    assert depth_two
    print("six-site covers, need both interior colors", cases, depth_two)


def all_paths(n, edges):
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        adj[a].append((b, i))
        adj[b].append((a, i))

    def extend(seq, used, labels):
        end = seq[-1]
        if seq[0] <= end:
            yield used, (1 << seq[0]) | (1 << end), labels
        for w, i in adj[end]:
            if used >> w & 1 == 0:
                yield from extend(seq + [w], used | (1 << w), labels | (1 << i))

    for u in range(n):
        yield from extend([u], 1 << u, 0)


def endpoint_tests():
    n = 5
    pairs = list(combinations(range(n), 2))
    graph_count = tests = winning_changes = exact = lost = new_pairing = 0
    for mask in range(1, 1 << len(pairs)):
        edges = [e for i, e in enumerate(pairs) if mask >> i & 1]
        paths = sorted(set(all_paths(n, edges)))
        # Disallow bridges. Every edge must also have another route.
        if not all(any(ends == (1 << u) | (1 << v) and labels >> i & 1 == 0
                       for _, ends, labels in paths)
                   for i, (u, v) in enumerate(edges)):
            continue
        graph_count += 1
        prices = [1 + (mask + 2 * u + 3 * v) % 9 for u, v in edges]
        sizes = [0]
        for p in prices:
            sizes += [t + p for t in sizes]
        packs = [(ends, labels, 1, used.bit_count())
                 for used, ends, labels in paths]
        for (s, t, e), (u, v, f) in combinations(paths, 2):
            if s & u == 0:
                packs.append((t | v, e | f, 2, (s | u).bit_count()))
        for h in (1, 2):
            legal = [z for z in packs if z[2] <= h]
            coverage = max(z[3] for z in legal)
            U = {t for t, e, j, a in legal if a == coverage}
            for cap in (1, 3, 6):
                # Discount factor 1/4 tests the endpoint comparison at a
                # nontrivial scale, not the constants for the limit proof.
                score = [0]
                expensive = 0
                for index, p in enumerate(prices):
                    if p > cap:
                        expensive |= 1 << index
                    s = 3 * min(cap, p) + p
                    score += [t + s for t in score]
                for pool in U:
                    allowed = [z for z in legal if z[0] & pool == z[0]]
                    used, base, b, _ = max(allowed, key=lambda z: score[z[1]] + 4 * z[2])
                    original = sizes[base] + b
                    assert original >= coverage
                    tests += 1
                    winning_changes += used != pool
                    for tips, alt, r, _ in allowed:
                        if alt == base and b == r:
                            continue
                        removed = sizes[base & ~alt] + max(0, b - r)
                        added = sizes[alt & ~base] + max(0, r - b)
                        assert added <= 4 * removed
                        if tips != used:
                            new_pairing += 1
                        if alt & ~base & expensive == 0:
                            assert added <= removed
                            exact += 1
                        if added > removed:
                            lost += 1
    print("bridgeless inputs, optimizations, winners dropping ends")
    print(graph_count, tests, winning_changes)
    print("different end sets, exact comparisons, physical improvements above cutoff")
    print(new_pairing, exact, lost)
    assert min(winning_changes, exact, lost, new_pairing) > 0


if __name__ == "__main__":
    assert __debug__
    segment_covers()
    endpoint_tests()
