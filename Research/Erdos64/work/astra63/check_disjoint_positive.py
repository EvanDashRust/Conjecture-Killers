"""Bounded first-disjoint-step search. See disjoint_positive.md."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
import sys

from small_matching import add, lengths, pairs


# Ports in order c,d,x,w. Path extrema are raw lengths in the interval.
def extrema(graph, jump=None):
    low = [float('inf')] * 4
    maximum = clean_x = float('-inf')
    for start in (0, 1):
        stack = [(start, 0, 0, jump is not None)]
        while stack:
            v, seen, cost, need = stack.pop()
            seen |= 1 << v
            if need and v in jump:
                q = jump[0] ^ jump[1] ^ v
                if not seen >> q & 1:
                    stack.append((q, seen, cost, False))
                continue
            if v >= 2 and v < 4 and not need:
                maximum = max(maximum, cost)
                if not seen >> (5 - v) & 1:
                    ix = 2 * start + (v - 2)
                    low[ix] = min(low[ix], cost)
                    if v == 2:
                        clean_x = max(clean_x, cost)
            for q in graph[v]:
                if not seen >> q & 1:
                    stack.append((q, seen, cost + 1, need))
    return low, maximum, clean_x


def search(fc, fd, u, p, counts, outputs, audit, visits=False):
    # The terminal approaches are the two bare arms with 0, 1 or 2 moves.
    forbidden = {(1, 1): {2, 6}, (1, 2): {2, 5, 6},
                 (2, 1): {2, 5, 6}, (2, 2): {4, 5}}[fc, fd]
    floors = tuple(max(1, l) for l in (u - fc, p - fc, u - fd, p - fd))
    A = u + p - fc - fd
    bound = 2 * A + 3
    min_s = max(floors[0], floors[2])
    if visits:
        # Both orders through the other input exist in the single block.
        min_s += 2 if fc == fd == 2 else 3
    min_m = floors[1] + floors[0] + floors[2]  # w,c,x,d
    seen = set()

    def limits(graph):
        low, m, s = extrema(graph)
        m, s = max(m, min_m), max(s, min_s)
        if m + s > bound or any(l < f for l, f in zip(low, floors)):
            return
        if any(l in forbidden for l in lengths(graph, 0, 1, limit=6)):
            return
        return m, s

    def direct(graph, i, j):
        for n in range(1, bound):
            if n == 1 and (j in graph[i] or (i, j) in ((0, 1), (2, 3))):
                continue
            if any(t+n in (4, 8) for t in lengths(graph, i, j, limit=7)):
                continue
            if limits(add(graph, ((i, j), (n,)))):
                yield n

    def visit(graph):
        if graph in seen:
            return
        seen.add(graph)
        counts['states'] += 1
        counts['order'] = max(counts['order'], len(graph))
        sizes = limits(graph)
        if not sizes:
            return
        m, s = sizes

        @lru_cache(None)
        def ears(i, j):
            counts['queries'] += 1
            low, mi, si = extrema(graph, (i, j))
            # A physical crossing using the ear always exists in a 2-connected cap.
            assert mi >= 0
            lo = 2 if j in graph[i] or (i, j) in ((0, 1), (2, 3)) else 1
            lo = max(lo, max(f-l for f, l in zip(floors, low)))
            hi = bound - s - mi
            if si >= 0:
                hi = min(hi, bound - m - si, (bound - mi - si) // 2)
            ans = []
            if lo <= hi:
                bad = {z-h for h in lengths(graph, i, j, limit=7) for z in (4, 8)}
                bad.update(z-h for h in lengths(graph, 0, 1, limit=6, jump=(i, j))
                           for z in forbidden)
                ans = [t for t in range(lo, hi + 1) if t not in bad]
            if audit:
                if callable(audit):
                    exact = audit(graph, i, j, fc, fd, u, p, visits)
                else:
                    exact = list(direct(graph, i, j))
                assert exact == ans, (graph, i, j, ans, exact)
            return ans

        def choices(i):
            other = sorted(set(range(len(graph))) - {i})
            for j in other:
                ts = ears(*sorted((i, j)))
                if 1 in ts:
                    yield ((i, j), (1,))
                for t in ts:
                    if t >= 2 and max(ts) >= max(2*t, t+9):
                        counts['two-contact options'] += 1
                        yield ((i, j), (t,))
            for j, k in combinations(other, 2):
                left = ears(*sorted((i, j)))
                right = ears(*sorted((i, k)))
                if not left or not right:
                    continue
                for r, t, v in product(left, right, ears(j, k)):
                    x = r + t - v
                    if x % 2 == 0 and 0 < x < 2 * min(r, t):
                        yield ((i, j, k), (x//2, r-x//2, t-x//2))

        options = None
        for i, ns in enumerate(graph):
            if len(ns) < 3 - (i < 4):
                candidates = list(choices(i))
                if not candidates:
                    return
                if options is None or len(candidates) < len(options):
                    options = candidates
        if options is None:
            counts['degree complete'] += 1
            proper = [min(lengths(graph, a, b, 15 ^ (1 << a) ^ (1 << b)),
                          default=float('inf')) for a, b in pairs]
            if A == min(proper[0]+proper[3], proper[1]+proper[2]):
                outputs.add((fc, fd, u, p, graph))
            options = (o for i in range(len(graph)) for o in choices(i)
                       if min(o[0]) == i)
        for option in options:
            visit(add(graph, option))

    legs = (floors[2], floors[3], floors[1])  # x,d,w,c
    slack = bound - min_s - sum(legs)
    for extra in product(range(slack + 1), repeat=3):
        if sum(extra) <= slack:
            counts['starts'] += 1
            start = add(((),) * 4, *((e, (l + r,)) for e, l, r in
                           zip(((2, 1), (1, 3), (3, 0)), legs, extra)))
            visit(start)


def run(audit):
    counts = Counter()
    outputs = set()
    for fc, fd in product((1, 2), repeat=2):
        for p in range(1 + min(fc, fd), 7):
            for u in range(1 + min(fc, fd), p + 4):
                if p <= u + 3:
                    search(fc, fd, u, p, counts, outputs, audit)
    print(counts)
    for result in sorted(outputs):
        print(result)
    assert outputs == {
        (1, 2, 3, 3, ((4, 5), (2, 3), (1, 5), (1, 4), (0, 3, 5), (0, 2, 4))),
        (2, 1, 3, 3, ((2, 3), (4, 5), (0, 4), (0, 5), (1, 2, 5), (1, 3, 4)))}


if __name__ == '__main__':
    run('--audit' in sys.argv)
