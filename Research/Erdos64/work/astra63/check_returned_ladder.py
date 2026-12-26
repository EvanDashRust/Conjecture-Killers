"""Finite controls for exterior_potential.md. Run python -B, Python 3.10+.

Artificial positive prices stand for private unit subdivisions. The graphs
test geometry and arithmetic without the comparison or degree hypotheses.
"""
from collections import defaultdict
from itertools import accumulate, product
from sys import version_info

from check_truncated_potential import flood, routes


def graph(left, right, D, slack):
    """Two rails with terminal pairs at each index. A private branch
    supplies both returned and maximal prices in a connected open interior.
    At every level except the last, retaining either branch is free for J.
    """
    m = len(left)+1
    assert len(right)+1 == m
    x = list(range(m))
    y = list(range(m, 2*m))
    mid = [list(range(2*m+3*i, 2*m+3*i+3)) for i in range(m)]
    g = [{} for _ in range(5*m+1)]
    a, b = (list(accumulate(seq, initial=0)) for seq in (left, right))
    p = [2*D-1-u-v for u, v in zip(a, b)]
    assert p[-1] >= D

    def edge(i, j, w):
        assert i != j and w > 0 and j not in g[i]
        g[i][j] = g[j][i] = w

    for rail, w in ((x, left), (y, right)):
        for i, j, h in zip(rail, rail[1:], w):
            edge(i, j, h)
    for i, (u, v, w) in enumerate(mid):
        edge(x[i], u, 1)
        edge(u, v, p[i]-2)
        edge(u, w, 1)
        edge(w, v, p[i]-3+slack)
        edge(v, y[i], 1)

    def price(walk, cycle=False):
        assert (walk[0] == walk[-1]) == cycle
        assert len(set(walk)) == len(walk)-int(cycle)
        return sum(g[i][j] for i, j in zip(walk, walk[1:]))

    adj = [sum(1 << v for v in row) for row in g]

    def spec(i, allowed):
        mask = sum(1 << j for j in allowed)
        # Prune a branch once the unused vertices disconnect it from
        # the destination. Cross-check the unpruned DFS on small hosts.
        prices = []
        todo = [(x[i], mask, 0)]
        while todo:
            v, free, cost = todo.pop()
            if v == y[i]:
                prices.append(cost)
                continue
            free ^= 1 << v
            keep = flood(adj, 1 << y[i], free)
            for w, value in g[v].items():
                if keep >> w & 1:
                    todo.append((w, keep, cost+value))
        if m <= 5:
            assert sorted(prices) == sorted(cost for _, cost in routes(g, x[i], y[i], mask))
        return sorted(prices)

    for i in range(m):
        both = x[i:] + y[i:] + sum(mid[i:], [])
        own = [x[i], y[i], *mid[i]]
        k = [p[i], p[i]+slack]
        assert spec(i, both) == sorted((m-i)*k)
        assert spec(i, own) == k
        if i < m-1:
            assert set(spec(i, set(both)-set(mid[i]))) == set(k)
    return g, x, y, mid, a, b, p, price, edge


def detours(i, x, y, mid, a, b, p, price):
    # Four contacts. j,j+1 supply an actual two-unit adjustment on
    # the second crossing, independently of all large maximal prices.
    j = next(j for j in (i+1, i+2) if a[j+1]-a[j] == 1)
    end = i+3
    paths = [x[i:end+1]]
    for r in (j, j+1):
        paths.append([x[i], *mid[i][:2], *y[i:r+1],
                      *reversed(mid[r][:2]), *x[r:end+1]])
    base = a[end]-a[i]
    h = p[i]-(a[j]-a[i])
    assert h == p[j]+b[j]-b[i]
    assert [price(path)-base for path in paths] == [0, 2*h, 2*h-2]
    return h, paths


def small():
    n = 0
    for left in product(range(1, 4), repeat=3):
        if any(u > 1 and v > 1 for u, v in zip(left, left[1:])):
            continue
        for right in product(range(1, 4), repeat=3):
            for slack in (1, 10**9):
                g, x, y, mid, a, b, p, price, _ = graph(left, right, 32, slack)
                detours(0, x, y, mid, a, b, p, price)
                n += 1
    print('four-rung physical controls', n, 'two branches at every free step')


def long():
    slack = 10**8
    left = [1, 2, 1, 3, 1]*3
    right = [2, 3, 3, 1, 1]*3
    g, x, y, mid, a, b, p, price, edge = graph(left, right, 128, slack)
    # Mimic a new exit from a later branch to a lost right rail.
    # The last step meets a new right pole, outside the entire test ladder.
    first, second, dest = 1, 2, 6
    u, v, w = mid[first]
    l, r, z0 = mid[second]
    out = len(g)
    g.extend([{}, {}])
    edge(mid[dest][0], out, 1)
    edge(out, out+1, 1)
    exit_walk = [*x[:first+1], u, w, v, *y[first:second+1], r, z0, l,
                 *x[second:dest+1], mid[dest][0], out, out+1]
    assert price(exit_walk) >= 2*min(p[i]+slack for i in (first, second))
    print('simple exit price', price(exit_walk), 'initial maximum', p[0]+slack)
    hs, families = zip(*(detours(i, x, y, mid, a, b, p, price) for i in (2, 6, 10)))
    assert all(i > j for i, j in zip(hs, hs[1:]))
    walks = []
    for indices in product(range(3), repeat=3):
        walk = [x[0], x[1]]
        for f, i in zip(families, indices):
            walk.extend(f[i])
        walk.extend(x[14:])
        gain = sum(0 if i == 0 else 2*(h+1-i) for h, i in zip(hs, indices))
        assert price(walk) == a[-1]+gain and set(walk).isdisjoint((y[0], y[-1]))
        walks.append(walk)
    # Set up known closer prices to check the exact endpoint arithmetic.
    # Each arm deliberately visits its own opposite contact.
    z = 5*len(x)
    power = 4096
    chosen = walks[17]
    ti = price(chosen)//2
    tj = price(chosen)-ti
    for i, offset in ((0, ti), (-1, tj)):
        edge(y[i], z, power-offset-p[i])
    assert (a[0]+ti-a[-1]-tj) % 2 == 0
    cycle = [z, y[0], *reversed(mid[0][:2]), *chosen, *mid[-1][:2], y[-1], z]
    assert price(cycle, True) == 2*power
    print('simultaneous routes', len(walks), 'half gains', hs,
          'designed closer cycle', price(cycle, True))


def integer(hs, D, s):
    assert len(set(hs)) == len(hs) >= 4*s
    assert D <= min(hs) <= max(hs) < 2*D
    lo = sum(hs[:s])-s
    hi = lo+s
    bins = defaultdict(list)
    for h in hs[s:2*s]:
        bins[(h-D)//s].append(h)
    for group in bins.values():
        group.sort()
        half = len(group)//2
        for i in range(half):
            u, v = group[i], group[len(group)-half+i]
            assert half <= v-u <= hi-lo
            lo += u
            hi += v
    assert hi-lo >= 2*D
    hi += sum(hs[2*s:])
    assert lo <= 4*s*D and hi >= len(hs)*D//2
    bits = 1
    for h in hs:
        bits |= (bits << h) | (bits << (h-1))
    assert ((bits >> lo) & ((1 << (hi-lo+1))-1)).bit_count() == hi-lo+1
    print('exact integer DP', D, len(hs), s, 'covered', lo, hi)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    small()
    long()
    for D, s in ((512, 128), (2048, 320)):
        for f in (1, -1, 31):
            integer([D+(i*f) % D for i in range(4*s)], D, s)
    # Without the unit adjustment even h and choices 0,2h miss 2 mod 4.
    bits = 1
    for h in range(64, 128, 2):
        bits |= bits << (2*h)
    assert all(i % 4 == 0 for i in range(bits.bit_length()) if bits >> i & 1)
    print('negative control without unit changes misses all gains 2 mod 4')
    print('PASS. No degree, comparison, or asymptotic certification.')
