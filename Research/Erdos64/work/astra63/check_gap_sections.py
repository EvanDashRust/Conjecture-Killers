"""Finite controls for gap_sections.md and no_macro_gap.md. Python 3.10+.

The small graphs do not assume degree, girth or comparison hypotheses.
No assertion here tests an asymptotic comparison.
"""
from collections import Counter
from itertools import combinations, product
from math import gcd
from sys import version_info

from check_truncated_potential import flood, members


def cuts(adj, universe, left, right):
    # Terminal deletion is allowed, including a trivial common terminal.
    for k in range(universe.bit_count()+1):
        found = []
        for vs in combinations(members(universe), k):
            mask = sum(1 << v for v in vs)
            if not (flood(adj, left, universe ^ mask) & right):
                found.append(mask)
        if found:
            assert all((left & right & universe) & ~m == 0 for m in found)
            return found
    raise AssertionError


def partition():
    # Two cells on the five-site spine 0--1--2--3--4. Vertex 2 is
    # the gap, 5 and 6 are off-spine. Exhaust every extra edge set.
    n = 7
    p, v = 31, (1 << n)-1
    a, b, gap = 3, 24, 4
    spine = [0]*n
    other = []
    for i, j in combinations(range(n), 2):
        if i+1 == j < 5:
            spine[i] |= 1 << j
            spine[j] |= 1 << i
        else:
            other.append((i, j))
    tally = Counter()
    for mask in range(1 << len(other)):
        edges = spine.copy()
        for t in members(mask):
            i, j = other[t]
            edges[i] |= 1 << j
            edges[j] |= 1 << i
        for s in cuts(edges, v, a, b):
            u = gap | s
            free = v ^ u
            target = sum(1 << i for i in members(free) if edges[i] & u)
            for t in cuts(edges, free, p & free, target):
                retained = flood(edges, p, free ^ t) | t
                new = [edges[i] & retained if retained >> i & 1 else 0 for i in range(n)]
                restore = p & s & ~gap
                for i in members(p ^ gap):
                    new[i] |= spine[i] & ~gap
                lc = flood(new, 1, v)
                rc = flood(new, 8, v)
                assert lc & p == a and rc & p == b and not lc & rc
                for i in members((lc | rc) & ~(restore | t)):
                    assert new[i] == edges[i]
                tally['restorations'] += 1
                tally['off_path_cut'] += bool(s & ~p)
                tally['second_cut_off_path'] += bool(t & ~p)
                tally['both_rail_tips'] += bool(s & a and s & b)
                tally['common_terminals'] += bool(target & p)
    assert all(tally[k] for k in ('off_path_cut', 'second_cut_off_path',
                                 'both_rail_tips', 'common_terminals'))
    print('seven-site supergraphs', 1 << len(other), sorted(tally.items()))


def geometry():
    # The weighted spine has two arm starts 24 apart, with three
    # independent choices strictly inside. Arms may share a target.
    tally = Counter()
    start, end, price = 32, 56, 96
    for side, u, v, w, r, menu in product((0, 1), range(13), range(13),
                                         range(2, 6), range(2, 6),
                                         ((0, 1, 5), (0, 2, 6))):
        yi, yj = (u+1, v+1) if not side else (price-13+u, price-13+v)
        xs = sorted({0, start, 38, 39, 45, 46, 52, end, yi, yj, price})
        g = [{} for _ in range(len(xs)+8)]
        def edge(i, j, cost):
            assert i != j and j not in g[i] and cost > 0
            g[i][j] = g[j][i] = cost
        def span(i, j):
            direction = 1 if i <= j else -1
            return list(range(xs.index(i), xs.index(j)+direction, direction))
        def cost(path, cycle):
            assert (path[0] == path[-1]) == cycle
            assert len(set(path)) == len(path)-int(cycle)
            return sum(g[i][j] for i, j in zip(path, path[1:]))
        for i in range(len(xs)-1):
            edge(i, i+1, xs[i+1]-xs[i])
        l, m = len(xs), len(xs)+1
        for i, j, t, length in ((yi, start, l, w), (yj, end, m, r)):
            edge(xs.index(i), t, 1)
            edge(t, xs.index(j), length-1)
        for j, (i, k) in enumerate(((38, 39), (39, 45), (46, 52))):
            for c in (1, 2):
                mid = m+2*j+c
                edge(xs.index(i), mid, k-i)
                edge(mid, xs.index(k), menu[c])
        if yi < yj:
            new = (span(0, yi)+[l]+span(start, yj)+[m]+span(end, price)
                   if not side else
                   span(0, start)+[l]+span(yi, end)+[m]+span(yj, price))
            saving = end-start+yj-yi-w-r
            assert cost(new, False) == price-saving and 0 < saving < 40
            tally['interlacing'] += 1
            continue
        base = end-start+yi-yj+w+r
        same_bit = (start-yi+w-end+yj-r) % 2 == 0
        assert same_bit == (base % 2 == 0)
        arithmetic = {sum(vs) for vs in product(menu, repeat=3)}
        actual = set()
        for picks in product(range(3), repeat=3):
            path = [xs.index(start)]
            for i, j in zip(span(start, end), span(start, end)[1:]):
                if xs[i] in (38, 39, 46):
                    idx = (38, 39, 46).index(xs[i])
                    if picks[idx]:
                        path.append(m+2*idx+picks[idx])
                path.append(j)
            path += [m]+span(yj, yi)+[l, xs.index(start)]
            length = cost(path, True)
            assert length == base+sum(menu[c] for c in picks)
            actual.add(length-base)
            tally['simple_cycles'] += 1
        assert actual == arithmetic
        if not same_bit and gcd(*menu) == 2:
            assert 32-base not in actual and 64-base not in actual
            tally['wrong_bit_even_menu'] += 1
        if same_bit and 32-base in actual:
            tally['dyadic_shared' if yi == yj else 'dyadic_distinct'] += 1
    assert all(tally[key] for key in ('dyadic_shared', 'dyadic_distinct',
                                      'wrong_bit_even_menu', 'interlacing'))
    print('physical routing', sorted(tally.items()))

def arithmetic():
    # All subcell occupancy masks at the first two small subdivision
    # counts. Excess over the pairing bound forces the required distance.
    for n in (8, 16):
        step = n//2-3
        largest = max(s.bit_count() for s in range(1 << n) if not (s & (s >> step)))
        assert largest <= n//2+3
        for i in range(n-step):
            for j, k in product(range(4), repeat=2):
                delta = 4*step+k-j
                d = 2*n
                assert 4*d <= n*(d-delta) <= 8*d
        print('subcells', n, 'maximum avoiding occupancy', largest)
    # Exercise the forward slope scan, with arbitrary jumps in position.
    tested = 0
    for jumps in product((1, 2, 5, 35), repeat=8):
        z = [0]
        for a in jumps:
            z.append(z[-1]+a)
        i = 0
        saved = []
        while i < len(z):
            j = next((j for j in range(i+1, len(z))
                      if z[j]-z[i] > 8*(j-i)), None)
            if j is None:
                saved.append(i)
                i += 1
            else:
                i = j
        assert 8*(len(z)-len(saved)) <= z[-1]
        assert all(z[j]-z[i] <= 8*(j-i) for i in saved for j in range(i+1, len(z)))
        tested += 1
    print('slope instances', tested)
    # Check the Pluennecke-Ruzsa growth inequality directly on small sets.
    sets = [set(members(i)) for i in range(1, 1 << 7)]
    for a in sets:
        signed = {i+j+k-l for i, j, k, l in product(a, repeat=4)}
        for z in sets:
            assert len({i+j for i in a for j in z})**4 >= len(z)**3*len(signed)
    print('signed versus ordinary ordered pairs', len(sets)**2)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    arithmetic()
    geometry()
    partition()
    print('PASS. Finite local tests only.')
