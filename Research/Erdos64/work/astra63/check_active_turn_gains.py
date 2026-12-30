"""Finite controls for active_turn_gains.md and close_origin_projection.md.

Python 3.10+, assertions enabled. No graph package required. The synthetic
cycle is a positive test of the local choices, not a denial example.
"""

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, pairwise
from random import Random


def quarters():
    total = 0
    for f in (1, 2):
        for sites in combinations(range(17), 13):
            lo, hi = Fraction(0), Fraction(16)
            charged = 0
            while True:
                q = (hi - lo) / 4
                first = [v for v in sites if lo <= v <= lo + q]
                last = [v for v in sites if hi - q <= v <= hi]
                if len(first) >= f and len(last) >= f:
                    break
                if len(first) < f:
                    charged += len(first)
                    lo += q
                else:
                    charged += len(last)
                    hi -= q
                assert charged <= 10 and hi - lo >= 1
            assert first[-1] < last[0]
            total += 1
    return total


@dataclass(frozen=True)
class Turn:
    a: int
    b: int
    ua: int
    ub: int
    uxbase: int
    passive_bit_a: int
    passive_bit_b: int
    active_bit: int

    def cost(self, x, flip):
        assert self.a < x < self.b
        incoming = self.ub if flip else self.ua
        mid = abs((self.b if flip else self.a) - x)
        outgoing = self.uxbase + (
            (self.active_bit + self.passive_bit_b + x - self.uxbase) % 2
        )
        total = incoming + mid + outgoing
        assert total % 2 == (self.passive_bit_a + self.passive_bit_b) % 2
        return total

    def gain(self, x):
        change = self.ub - self.ua + self.a + self.b - 2 * x
        assert change == self.cost(x, True) - self.cost(x, False)
        assert change % 2 == 0
        return change


def sample(rng):
    y1, y2, col = (rng.randrange(2) for _ in range(3))
    a = rng.randint(0, 40)
    b = rng.randint(1000, 1040)

    def adjust(x):
        u = rng.randint(400, 800)
        return u + (u + x + y1 + col) % 2

    return Turn(a, b, adjust(a), adjust(b), rng.randint(400, 800), y1, y2, col)


def pair(rng, h, Q, W, K):
    turns = [sample(rng) for _ in range(h)]
    stored = {}
    owners = {}
    pairs = []
    choices = {}
    negatives = 0
    for i, t in enumerate(turns):
        xs = list(range(50 + rng.randrange(3), 996, 3))
        rng.shuffle(xs)
        avail = {}
        for x in xs:
            H = t.gain(x)
            if H < 0:
                negatives += 1
            key = H // Q
            if key not in stored:
                avail[key] = x
            else:
                prior, j, xold = stored[key]
                if abs(H - prior) < W:
                    continue
                assert W <= abs(H - prior) < Q
                for old in owners.pop(j):
                    del stored[old]
                choices[i] = x
                choices[j] = xold
                pairs.append((i, j))
                break
        else:
            assert len(avail) >= K
            owners[i] = list(avail)[:K]
            for key in owners[i]:
                x = avail[key]
                stored[key] = (t.gain(x), i, x)
    assert negatives and len(pairs) >= h // 3
    for i in owners:
        choices[i] = stored[owners[i][0]][2]
    assert len(owners) * K == len(stored)
    assert len(owners) + 2 * len(pairs) == h and len(choices) == h
    used = set()
    changes = []
    low = [False] * h
    for i, j in pairs:
        assert i not in used and j not in used and i != j
        used.update((i, j))
        xi, xj = choices[i], choices[j]
        ci, cj = turns[i], turns[j]
        p = ci.cost(xi, True) + cj.cost(xj, False)
        q = ci.cost(xi, False) + cj.cost(xj, True)
        assert p - q == ci.gain(xi) - cj.gain(xj)
        low[i], low[j] = (p < q, p > q)
        changes.append((abs(p - q), i, j))
    return turns, choices, low, changes


def synthetic(rng, e):
    all_turns = []
    shifts = []
    for Q, W, K in [(16, 2, 12), (96, 18, 2), (416, 64, 1)]:
        turns, xs, low, part = pair(rng, 48, Q, W, K)
        offset = len(all_turns)
        shifts.extend((w, i + offset, j + offset) for w, i, j in part)
        all_turns.extend((t, xs[i], low[i]) for i, t in enumerate(turns))
    h0 = 40
    # A physical active bin is used just once. Each passive bin is a
    # single point with two incident links. A connector is a separate
    # active bin with two tips at distance one between adjacent triples.
    order = list(range(len(all_turns)))
    rng.shuffle(order)
    reverse = {i: rng.randrange(2) for i in order}
    ends = {}
    for i in order:
        turn = all_turns[i][0]
        a, b = turn.passive_bit_a, turn.passive_bit_b
        ends[i] = (b, a) if reverse[i] else (a, b)
    connection = []
    for i, j in pairwise(order):
        bit1, bit2 = ends[i][1], ends[j][0]
        cost = 501 + (1 + bit1) % 2 + 1 + 501 + bit2
        assert cost % 2 == (bit1 + bit2) % 2
        connection.append(cost)
    # For the first h0 connectors the first link p is one cheaper than u.
    # The low representative can add e at its own tips.
    B0 = sum(t.cost(x, f) for t, x, f in all_turns) + sum(connection) - h0
    increments = [(e, None, None)] * h0 + shifts
    # Store the choices between alternatives by an exact subset-sum DP.
    reachable = 1
    history = []
    for w, _, _ in increments:
        history.append(reachable)
        reachable |= reachable << w
    R = sum(w for w, _, _ in increments)
    assert all((reachable >> w) & 1 for w in range(0, R + 1, 2))
    P = 1 << (2 * (B0 + R) - 1).bit_length()
    bill = B0
    extra = []
    while bill < P - R // 2:
        qw = 998 + 2 * rng.randrange(3)
        extra.append(qw)
        bill += qw
    # The closing neutral turn has its prescribed parity.
    closing = 1000 + ((ends[order[0]][0] + ends[order[-1]][1]) % 2)
    bill += closing
    assert bill % 2 == 0 and 0 <= P - bill <= R
    target = P - bill
    chosen = [f for _, _, f in all_turns]
    unit = 0
    for before, (w, i, j) in reversed(list(zip(history, increments))):
        if (before >> target) & 1:
            continue
        target -= w
        assert target >= 0 and (before >> target) & 1
        if i is None:
            unit += 1
        else:
            chosen[i] = not chosen[i]
            chosen[j] = not chosen[j]
    assert target == 0 and unit <= h0
    actual = sum(t.cost(x, chosen[i]) for i, (t, x, _) in enumerate(all_turns))
    actual += sum(connection) - h0 + unit * e + sum(extra) + closing
    assert actual == P
    return len(shifts), P, R


def deficit():
    # Integer prices, theta=1/n, F_* simulated at the upper limit W/(8n).
    count = 0
    for n in (1, 2, 3, 5, 11, 31, 100):
        for W in (64, 127, 251):
            buckets = {}
            for price in range(W // 2 + 1, W + 1):
                d = W - price
                j = (4 * n * d + W).bit_length()
                buckets.setdefault(j, []).append(price)
            for b in buckets.values():
                for i in b:
                    for j in b:
                        assert 4 * n * j > 4 * (2 * n - 1) * i - 4 * n * W + W
                        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions")
    print("End-quarter systems", quarters())
    print("Gap class ordered comparisons", deficit())
    for e in (1, 2):
        results = [synthetic(Random(seed), e) for seed in range(100)]
        print(
            "Unit change",
            e,
            "cycles",
            len(results),
            "fewest paired turns",
            min(m for m, _, _ in results),
            "minimum width",
            min(w for _, _, w in results),
            "powers",
            sorted({p for _, p, _ in results}),
        )
