"""Finite checks of mixed modes, not a formal proof of their activation or rank."""

from itertools import combinations, product
from math import gcd
from random import Random

random = Random(142553)


def plus(a, b, q=None):
    if q is None:
        return {u + v for u in a for v in b}
    return {(u + v) % q for u in a for v in b}


def check_growth(q):
    data = []
    for a, b, c in product(range(q), repeat=3):
        x = {0, a, b}
        y = {0, c}
        if gcd(q, a, b, c) != 1:
            continue
        d = len(plus(plus(x, {-u for u in x}, q),
                     plus(y, {-v for v in y}, q), q))
        data.append((x, y, d))
    checked = 0
    for size in range(1, q//2+1):
        for z in combinations(range(1, q), size - 1):
            current = set(z) | {0}
            for x, y, d in data:
                b = max(len(plus(current, menu, q)) for menu in [x, y]) - size
                assert 40 * b >= min(size, d)
                checked += 1
    return checked


def simulate():
    # One mode covers coarse multiples, the other fills the low digits.
    # Sets contain both zero and their own maximum.
    levels = []
    for i in range(60):
        a = random.randrange(2, 13)
        b = random.randrange(3, 8)
        levels.append(({d * a for d in range(b)}, set(range(a))))
    reserve = {0}
    h = max(max(x) for pair in levels for x in pair)
    for x, y in levels[:36]:
        reserve = plus(reserve, random.choice((x, y)))
    if any(len({v % q for v in reserve}) < q for q in range(1, h+1)):
        return 0
    for pair in levels[36:]:
        mode = max(pair, key=max)
        new = plus(reserve, mode)
        assert len(new) >= len(reserve) + max(mode)
        reserve = new
    return 1


def orientation(kind, z, a, q, m):
    # Positions are effective physical coordinates. Return signed
    # difference after extension to fixed corners and the two arm modes.
    x, y = 11, 14
    costs = {0: 46, 1: 53, 2: 40}
    if kind == 2:
        return [(x + a+q + costs[2]-z, 0, 2, 1),
                (y + m-a+q + costs[2]-z, 1, 2, 0)]
    if kind == 0:
        if z > x:
            return [(x + a+q + costs[0]-z, 0, 0, 2),
                    (y + m-a+q + costs[0]-z, 1, 0, 2)]
        return [(z + a+q + costs[0]-x, 0, 0, 2),
                (z + m-a+q + costs[1]-y, 0, 1, 2)]
    if z > y:
        return [(x + a+q + costs[1]-z, 0, 1, 2),
                (y + m-a+q + costs[1]-z, 1, 1, 2)]
    return [(z + a+q + costs[0]-x, 1, 0, 2),
            (z + m-a+q + costs[1]-y, 1, 1, 2)]


def guard(inputs, outputs):
    static = inputs & outputs
    assert static
    if inputs == outputs:
        return {axis: axis for axis in inputs}
    stationary, = static
    start, = inputs - outputs
    end, = outputs - inputs
    return {stationary: stationary, start: end}


def check_options():
    m = 40
    t = {}
    comparisons = 0
    for kind, z, a in product(range(3), range(1, 40), range(1, m)):
        if kind == 0 and z == 11 or kind == 1 and z == 14:
            continue
        choices = orientation(kind, z, a, random.randrange(1, 8), m)
        key = kind, (z > [11, 14, 0][kind])
        const = choices[0][0] - choices[1][0] - 2*a
        assert t.setdefault(key, const) == const
        for price, before, after, straight in choices:
            assert straight not in {before, after}
            for outer in combinations(range(3), 2):
                g1 = guard(set(outer), {before, straight})
                g2 = {before: after, straight: straight}
                g3 = guard({after, straight}, set(outer))
                assert {g3[g2[g1[a]]] for a in outer} == set(outer)
                comparisons += 1
    return comparisons


if __name__ == "__main__":
    print("Cyclic growth rows", sum(check_growth(q) for q in range(2, 10)))
    print("Full residue reserve samples", sum(simulate() for _ in range(50)), "of 50")
    print("Signed cancellation and guard cases", check_options())
