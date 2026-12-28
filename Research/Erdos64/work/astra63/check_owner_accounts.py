"""Exact, small checks of the two scalar accounts used in half_density.md."""
from itertools import combinations_with_replacement, product
from pathlib import Path
import re

# A full-side record consists of (has zero, normalized value, endpoint and
# center increments). In the last increment -12 means no possible gain.
RECORDS = [
    (1, -2, 12, 0), (1, -1, 0, 0), (1, 1, 12, -6), (1, 2, 12, -12),
    (1, 3, 6, -6), (1, 4, 0, -6), (1, 5, 6, -12), (1, 6, 0, -12),
    (0, -8, 12, 0), (0, -4, 12, -12), (0, -3, 6, 0),
    (0, -1, 0, -6), (0, 0, 0, -12),
]
# zero flag, degree before passing to tree, normalizing term, retained price
TYPES = [(1, 3, 8, 0), (0, 2, -4, 12), (0, 1, -4, 12),
         (0, 2, 1, 6), (0, 1, 1, 9)]


def extend(typ, kids, parent):
    z, degree, c, price = typ
    missing = degree - len(kids) - parent
    assert missing >= 0
    base = c + sum(t for _, t, _, _ in kids)
    arms = sum(a for _, _, a, _ in kids)
    delta = max([0, arms-12] + [price+b for _, _, _, b in kids])
    return (int(z or any(j for j, *_ in kids)), base + delta,
            max(0, price-delta), max(-12, arms-12-delta))


def covered(r):
    z, t, a, b = r
    return any(h >= z and v <= t and v+i <= t+a and v+j <= t+b
               for h, v, i, j in RECORDS)


def controls():
    text = Path(__file__).with_name('check_half_mixed.cpp').read_text(encoding='utf8')
    block = text.split('static constexpr int T[][3] = ')[1].split('};')[0]
    rows = re.findall(r'{\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*}', block)
    assert [tuple(map(int, r)) for r in rows] == [v[1:] for v in RECORDS]
    checks = roots = 0
    low = 10**9
    for typ in TYPES:
        for n in range(typ[1]):
            for kids in combinations_with_replacement(RECORDS, n):
                assert covered(extend(typ, kids, 1)), (typ, kids)
                checks += 1
    for n in range(4):
        for kids in combinations_with_replacement(RECORDS, n):
            low = min(low, extend(TYPES[0], kids, 0)[1])
            roots += 1
    assert low == -2
    print("Retained envelope", len(RECORDS), "rows,", checks, "side transitions,",
          roots, "root transitions, lower bound", low)


def ledger():
    # Compare coefficients on a basis of independent counts. b and t
    # are the two specified dependent counts.
    for i in range(12):
        a, s, h, p, w, rho, X, d, delta, g, W, J = [int(i == j) for j in range(12)]
        b = a + 2*p - 2*rho
        t = h - p + w
        E = 2*h - b - delta
        U = 2*h - b + d - X - 2*w
        B = 2*t - g
        Y = 2*h - 2*J - W
        S = 12*W + 24*J + 8*a - 4*s + 5*X + 4*g + 6*rho - 5*d + 2*(p-w) + 4*w + 7*delta
        target = 56*(h+a+s) - 15*(3*a+4*s+b)
        assert S + 7*E + 5*U + 4*B + 12*Y == target
    print("Global identity verified on 12 coordinates")
    # Also keep two redundant rank-one checks. The two independent
    # bounds require 5d-2 > -2+4g and X+4g+10rho < 5d+6.
    rows = [''.join(map(str,(d,g,rho))) for d,g,rho in product(range(3),range(4),range(2))
            if 5*d > 4*g and 4*g+10*rho < 5*d+6]
    print("Required mixed rows", *rows)
    assert rows == ['100','101','110','200','201','210','211','220']


if __name__ == "__main__":
    assert __debug__
    ledger()
    controls()
