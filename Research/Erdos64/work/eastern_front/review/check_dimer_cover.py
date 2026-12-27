"""Exact interval covers for the one-dimensional dimer distance lemma.

A cell is [i,i+1), after division by 2^j / 128, with j >= 10.
All comparisons use integers.  No external packages.
"""
from math import isqrt

UNIT = 10**8
GAIN = 2*10**6


def allowed(lo, hi):
    """Relaxed distance test for integral cell bounds and hi >= 1."""
    for i in range(8):
        a = 1 << i
        if hi >= a and 2*lo <= 3*a:
            return True
    return False


def upper(width):
    """Twice the upper bound on a span within width whole cells."""
    return min(2*width, 3*(1 << (width.bit_length()-1)))


def ceil_sqrt(n):
    return isqrt(n-1)+1


COST = [0]+[ceil_sqrt(UNIT**2 * upper(i) // 2) if upper(i) <= 192 else 10**12
            for i in range(1, 194)]
FIRST = sum(1 << i for i in range(193) if allowed(i, i+1))
NEAR = [sum(1 << j for j in range(193) if allowed(abs(i-j)-1, abs(i-j)+1))
        for i in range(193)]


def points(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length()-1
        mask -= low


def cost(mask):
    """Minimum sum of rounded-up square-root costs of a partition."""
    indices = list(points(mask))
    best = [0]
    for end, j in enumerate(indices):
        best.append(min(best[t]+COST[j-indices[t]+1] for t in range(end+1)))
    return best[-1]


def certify(mask, required, limit):
    """Branch on whether a possible cell occurs.  Stop on a valid cover."""
    price = cost(mask)
    if price <= limit:
        return (1, 1, price)
    if cost(required) > limit:
        raise ValueError((limit, list(points(required)), cost(required)))
    anchors = list(points(required))
    # This heuristic affects only the order of the two exhaustive branches.
    def priority(i):
        return (5*(mask & ~NEAR[i]).bit_count()
                + 2*max(0, min(abs(i-j) for j in anchors)-2))
    pivot = max(points(mask ^ required), key=priority)
    bit = 1 << pivot
    assert required & ~NEAR[pivot] == 0
    a, b, c = certify(mask & NEAR[pivot], required | bit, limit)
    x, y, z = certify(mask ^ bit, required, limit)
    return (a+x+1, b+y, max(c,z))


def main():
    total = leaves = 0
    worst = 0
    for m in range(127, 193):
        assert (FIRST >> m) & 1
        cells = NEAR[m] & FIRST & ((2 << m)-1)
        anchors = 1 | (1 << m)
        limit = isqrt(m*(UNIT-GAIN)**2)
        a, b, c = certify(cells, anchors, limit)
        total += a
        leaves += b
        worst = max(worst, (c*UNIT + isqrt(m*UNIT**2)-1)//isqrt(m*UNIT**2))
    print("last cells", 127, "through", 192)
    print("nodes", total, "covers", leaves)
    print("square-root upper ratio", worst, "/", UNIT)


if __name__ == "__main__":
    main()
