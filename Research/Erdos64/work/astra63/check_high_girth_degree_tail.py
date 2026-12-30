"""Finite tests of high_girth_degree_tail.md, standard Python 3.10+.

The walks are tested directly after a marked deletion. The finite controls
are not claimed to be hypothetical minimal counterexamples.
"""

from fractions import Fraction
from random import Random


def exercise(s, colors, flags):
    H = (1 << s) - 1
    heights = [(1 << j) - 1 for j in range(1, s + 1)]
    n = len(colors)
    red = {i for i, a in enumerate(colors) if a}
    # Opposite directed arcs use indices differing in bit 0. A loop
    # has two orientations. Off-ring ends are marked and never used.
    edges = [(i, (i + 1) % n) for i in range(n)]
    fresh = n
    bad = set(flags)
    for i in range(n):
        if i not in red:
            edges.extend(((i, fresh), (fresh, fresh)))
            bad.add(fresh)
            fresh += 1
    arcs = []
    out = [[] for _ in range(fresh)]
    for a, b in edges:
        for u, v in [(a, b), (b, a)]:
            out[u].append(len(arcs))
            arcs.append((u, v))
    V = len(arcs)
    rho = Fraction(sum(len(out[v]) for v in red), V)
    # Initial directed edge uniform, its head starts time zero.
    state = [(int(y not in bad), 0, int(y not in bad)) for x, y in arcs]
    for t in range(H):
        nxt = [[0, 0, 0] for _ in arcs]
        for e, (_, v) in enumerate(arcs):
            m, c, w = state[e]
            if not m:
                continue
            weight = 2 // (len(out[v]) - 1)
            assert weight * (len(out[v]) - 1) == 2
            add = int(H - t in heights and v not in red)
            for f in out[v]:
                if f == (e ^ 1) or arcs[f][1] in bad:
                    continue
                nxt[f][0] += weight * m
                nxt[f][1] += weight * (c + m * add)
                nxt[f][2] += weight * w * (1 + add)
        state = nxt
    a, first, weighted = [
        Fraction(sum(state[e][j] for e, (_, v) in enumerate(arcs) if v in red), V << H)
        for j in range(3)
    ]
    assert a <= rho and weighted <= 1
    assert first >= s * (a - rho / 2)
    assert rho - a <= (H + 1) * Fraction(sum(len(out[v]) for v in bad), V)
    for h in heights:
        # Distinct directions from a midpoint cannot both reach a mark.
        for i in range(n):
            assert not ((i + h) % n in red and (i - h) % n in red)
    return weighted, a


def run():
    rng = Random(217)
    trials = positive = 0
    for s in range(2, 7):
        H = (1 << s) - 1
        assert 2 * sum((1 << (i + 1)) - 1 for i in range(1, s + 1)) <= 8 * H
        assert 6 * (H + 1) * (8 * H + 2) * 6 <= 200 * H * H * 4
        for shift in range(4):
            for period in [4, 8]:
                n = 8 * (H + 2)
                for reps in [1, 2]:
                    for loss in [0, 1, 3]:
                        colors = [(i - shift) % period < reps for i in range(n)]
                        flags = rng.sample(range(n), loss)
                        _w, a = exercise(s, colors, flags)
                        positive += int(a > 0)
                        trials += 1
    print("exact marked-walk controls", trials, "positive endpoint mass", positive)
    assert positive
    for _ in range(400):
        degrees = [rng.randrange(3, 50000) for _ in range(rng.randrange(10, 60))]
        assert sum(
            (1 << j) * sum(1 for d in degrees if d > (1 << j)) for j in range(2, 18)
        ) <= 2 * sum(degrees)
    print("dyadic tails", 400, "passed")


if __name__ == "__main__":
    run()
