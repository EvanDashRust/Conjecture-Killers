"""Finite controls for two_terminal_powers.md. Python 3.10+.
The graph asymptotics are not checked here.
"""

from itertools import combinations, permutations
from math import gcd
from random import Random


def trace(edges):
    adj = {v: [] for v in range(1, 9)}
    for a, b in [*edges, (2, 3), (4, 5), (6, 7), (8, 1)]:
        adj[a].append(b)
        adj[b].append(a)
    assert all(len(a) == 2 for a in adj.values())
    v = 1
    order = [v]
    while True:
        z = next((w for w in adj[v] if w not in order), None)
        if z is None:
            assert 1 in adj[v]
            return order
        order.append(z)
        v = z


def four_gap():
    cases = 0
    for p in permutations([5, 6]):
        for q in permutations([7, 8]):
            edges = [(1, p[0]), (2, p[1]), (3, q[0]), (4, q[1])]
            assert (len(trace(edges)) == 8) == (p[0] == 6 or q[0] == 8)
            cases += 1
    return cases


def same_bin():
    total = 0
    for xs in permutations(range(5), 3):
        for left, right in combinations((5, 6, 7), 2):
            order = sorted([*xs, left, right])
            # Every binary word in h on three records with every possible
            # relative order of the two h sites and three x sites.
            for seq in permutations(order):
                x = [seq.index(a) for a in xs]
                for word in range(8):
                    h = [
                        seq.index(left if (word >> j) & 1 else right) for j in range(3)
                    ]
                    if not all(
                        x[i] > h[j] and h[i] > x[j]
                        for i, j in combinations(range(3), 2)
                    ):
                        continue
                    assert h[0] != h[1] or h[1] != h[2]
                    if x[0] > x[1] > x[2]:
                        assert x[2] < h[1] < x[0]
                    total += 1
    return total


def residues():
    total = 0
    for W in range(2, 85):
        u = W
        while u % 2 == 0:
            u //= 2
        for delta in range(1, 9):
            p = 1 << delta
            for a in range(1, p):
                b = p - a
                assert gcd(2 * a, 2 * b, u) == 1
                # Distances in Z/u with the two actual additions.
                reached = {0}
                while len(reached) < u:
                    nxt = reached | {
                        (v + step) % u for v in reached for step in (2 * a, 2 * b)
                    }
                    assert len(nxt) > len(reached)
                    reached = nxt
                total += 1
    return total


def ordered_correction(seed):
    rng = Random(seed)
    W = rng.randrange(2, 22)
    p = 1 << 17
    P = p << rng.randrange(5, 16)
    x = [5 + i * W for i in range((2 * W) ** 2 + 1)]
    y = [8 + i * W for i in range(len(x))]
    rng.shuffle(y)

    def longest(sign):
        chains = []
        # Smallest possible last value of a fixed-length monotone list.
        for i, a in enumerate(y):
            rank = next(
                (j for j, c in enumerate(chains) if sign * y[c[-1]] > sign * a),
                len(chains),
            )
            chosen = chains[rank - 1] + [i] if rank else [i]
            if rank == len(chains):
                chains.append(chosen)
            else:
                chains[rank] = chosen
        return chains[-1]

    seq = max((longest(1), longest(-1)), key=len)
    assert len(seq) >= 2 * W
    usedx = set()
    usedy = set()
    increments = [0]
    for idx in range(W):
        a, b = seq[2 * idx : 2 * idx + 2]
        start, end = sorted((y[a], y[b]))
        xt = set(range(x[a], x[b] + 1))
        yt = set(range(start, end + 1))
        assert xt.isdisjoint(usedx) and yt.isdisjoint(usedy)
        usedx.update(xt)
        usedy.update(yt)
        gain = 2 * p + (end - start) - (x[b] - x[a])
        assert gain % W == 2 * p % W and 0 < gain < 3 * p
        increments.append(increments[-1] + gain)
    assert any((P - v) % W == 0 for v in increments[:W])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print("Four-gap permutations", four_gap())
    print("Same-bin mixed orders", same_bin())
    print("Two extensions modulo odd parts", residues())
    for seed in range(100):
        ordered_correction(seed)
    print("Ordered disjoint power corrections", 100)
