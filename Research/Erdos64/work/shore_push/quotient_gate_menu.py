"""Exact two-input circular pass menus with separate per-output costs."""

from itertools import product
from math import gcd


def arc_costs(n, t, x, y):
    inputs = {0, t}
    outputs = {x, y}
    common = inputs & outputs
    if len(common) == 2:
        return [0]
    if common:
        anchor, = common
        a, = inputs - common
        b, = outputs - common
        step = (b - a) % n
        return [step if (anchor - a) % n > step else n - step]
    order = sorted(inputs | outputs)
    lengths = []
    for phase in (0, 1):
        pairs = [(order[i], order[(i + 1) % 4]) for i in (phase, phase + 2)]
        if all((a in inputs) != (b in inputs) for a, b in pairs):
            lengths.append(sum((b - a) % n for a, b in pairs))
    return lengths


def intrinsic_gcd(n, t, red, blue):
    menus = {(x, y): arc_costs(n, t, x, y) for x in red for y in blue}
    a, b = red[0], blue[0]
    within = [v - m[0] for m in menus.values() for v in m]
    mixed = [m[0] + menus[a, b][0] - menus[a, y][0] - menus[x, b][0]
             for (x, y), m in menus.items()]
    return gcd(*within, *mixed)


def run():
    for left, right in product((3, 4), repeat=2):
        n = left + right
        sites = [i for i in range(n) if i not in (0, left)]
        totals = {}
        for word in product((0, 1), repeat=len(sites)):
            red = [i for i, bit in zip(sites, word) if not bit]
            blue = [i for i, bit in zip(sites, word) if bit]
            if not red or not blue:
                continue
            g = intrinsic_gcd(n, left, red, blue)
            totals[g] = totals.get(g, 0) + 1
            assert g in (1, 2)
        print(left, right, sorted(totals.items()))


if __name__ == '__main__':
    run()
