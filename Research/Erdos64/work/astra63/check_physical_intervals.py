"""Finite controls for the gap repair, the parity lemma and physical intervals.

No third-party modules. The routing examples do not impose dyadic exclusion.
"""
from itertools import combinations, permutations, product
from sys import version_info


def path(s, t, cost, name):
    assert cost > 0 and s != t
    return [s] + [(name, j) for j in range(1, cost)] + [t]


def line(s, t):
    step = 1 if s <= t else -1
    return list(range(s, t+step, step))


def join(*parts):
    result = [parts[0][0]]
    for p in parts:
        assert result[-1] == p[0]
        result.extend(p[1:])
    return result


def simple(route, closed=False):
    if closed:
        return (len(route) >= 4 and route[0] == route[-1]
                and len(set(route)) == len(route)-1)
    return len(set(route)) == len(route)


def check_return():
    direct = both = misses = 0
    for left, target, right in permutations(range(8), 3):
        for p, q in product((2, 4, 8, 10), repeat=2):
            u = path(left, target, p, 'u')
            v = path(right, target, q, 'v')
            assert simple(join(u, line(target, left)), True)
            direct += 1
            old = join(u, v[::-1], line(right, left))
            assert simple(old, True) == (not min(left, right) < target < max(left, right))
            misses += not simple(old, True)
            assert simple(join(path(left, 99, p, 'a'), path(99, right, q, 'b'),
                               line(right, left)), True)
            both += 1
    assert misses > 0
    print('spine-target cycles', direct, 'old route repeats', misses,
          'off-spine cycles', both)


def gaps(a):
    return max((y-x for x, y in zip(a, a[1:])), default=1)


def check_parity():
    # The two translations to minimum zero preserve the requested parity
    # relative to the minima. Also test the extra assertion for larger u.
    spectra = [[0]+[k+1 for k in range(8) if mask >> k & 1]
               for mask in range(256)]
    windows = extended = sharp = 0
    for a, b in product(spectra, repeat=2):
        g, h = gaps(a), gaps(b)
        even = {x+y for x in a for y in b if (x+y) % 2 == 0}
        top = min(a[-1], b[-1])
        for lo in range(top+1):
            first = min(s for s in even if s >= lo)
            assert first-lo <= g+h-1
            if first-lo == g+h-1:
                sharp += 1
            windows += max(0, top-lo-g-h+2)
            extended += max(0, 16-max(top+1, lo+g+h-1)+1)
    for d in range(1, 120, 2):
        a = {0, d, 2*d}
        assert {x+y for x in a for y in a if 1 <= x+y <= 2*d-1} == {d}
    print('ordered spectra', len(spectra)**2, 'windows', windows,
          'extended', extended, 'tight lower endpoints', sharp)
    print('sharpness for 60 equal odd gaps')


def check_signatures():
    # Test the cut order and actual reversals on all permutations through 7.
    cases = turns = 0
    for n in range(1, 8):
        xs = [5*i for i in range(n)]
        for ys in permutations([5*(n+i) for i in range(n)]):
            p = 3
            s = [y-x-p for x, y in zip(xs, ys)]
            sig, pivot = [], []
            start = 0
            while start < n:
                j = max(range(start, n), key=ys.__getitem__)
                pivot.append(s[j])
                for i in range(start, j):
                    arm = path(xs[i], ys[i], p, i)
                    arm2 = path(xs[j], ys[j], p, j)
                    turn = join(arm, line(ys[i], xs[j]), arm2)
                    assert simple(turn)
                    saving = ys[j]-xs[i]-(len(turn)-1)
                    assert saving >= 0
                    sig.append(s[i]+s[j]+saving)
                    assert sig[-1] == 2*(ys[j]-xs[i])-4*p
                    turns += 1
                start = j+1
            for values in (pivot, sig):
                assert all(x > y for x, y in zip(values, values[1:]))
            assert len(set(pivot+sig)) * 2 >= n
            cases += 1
    print('cut orders', cases, 'simple reversals', turns)


def check_overlay():
    # Sites with indices 0,1,2,3 belong to the four endpoint groups
    # in cyclic order. Rotate the linear break through all four gaps.
    overlays = 0
    for pos in combinations(range(11), 6):
        for y0, y1 in combinations(range(pos[2], pos[3]+1), 2):
            for turn in (0, 1):
                a = pos[4:] if turn else pos[:2]
                b = y0, y1
                assert (a[-1] < b[0] if not turn else b[-1] < a[0])
                for start in range(4):
                    # Each group has two tips. Partners are in the opposite
                    # group in reverse order, even after rotating.
                    pairs = {frozenset((2*((i-start) % 4)+j,
                                        2*((i+2-start) % 4)+1-j))
                             for i in (0, 1) for j in (0, 1)}
                    route = [0, 5, 6, 3, 4, 1, 2, 7]
                    assert set(route) == set(range(8))
                    assert all(frozenset(route[i:i+2]) in pairs for i in range(0, 8, 2))
                    assert all(route[i+1] == route[i]+1 for i in (1, 3, 5))
                    overlays += 1
    runs = 0
    for left, x, right in combinations(range(8), 3):
        for b in range(left+1, right):
            if b == x:
                continue
            for y, w in permutations(range(10, 17), 2):
                assert (b-left)*(w-y) > 0 or (right-b)*(y-w) > 0
                runs += 1
    print('alternating four-ear overlays', overlays, 'interior run tests', runs)


def construct(remote, shift, reverse, bitmask):
    # Six disjoint source gaps, each 4 edges. A lower option has the
    # parity of the gap in the local case. The two-rail case offers
    # both possible individual lower parities, with even total.
    r = [0]
    for i in range(6):
        x = 1+5*i
        r.extend(line(r[-1], x)[1:])
        choice = (bitmask >> i) & 1
        if not remote:
            part = path(x, x+4, 2+shift*choice, ('near', i))
        else:
            c = 100+10*i
            d = c+2+(i % 2 if (shift == 2 or i < 5) else 0)
            if reverse:
                c, d = d, c
            # For step two, two of the three odd changes can be kept.
            if shift == 2 and i == 5:
                part = line(x, x+4)
            else:
                part = join(path(x, c, 2+shift*choice, ('out', i)),
                            line(c, d), path(d, x+4, 2, ('back', i)))
        r = join(r, part)
    return join(r, line(r[-1], 30))


def check_routes():
    total = attained = repeated = 0
    # D/128=32, use a 30-edge source and at most 8 target edges.
    D = 4096
    for remote, reverse, shift in product((0, 1), (0, 1), (1, 2)):
        available = {}
        for mask in range(64):
            r = construct(remote, shift, reverse, mask)
            assert simple(r) and r[0] == 0 and r[-1] == 30
            total += 1
            if len(r) % 2:
                available[len(r)-1] = r
        lo, hi = min(available), max(available)
        assert sorted(available) == list(range(lo, hi+1, 2))
        assert hi <= D//16 and hi-lo >= 6
        for target, a, g, h in product(range(9), range(2), (2, 3), (2, 3)):
            b = (a+target) % 2
            costs1 = list(range(2+a, D+g, g))
            costs2 = list(range(2+b, D+h, h))
            # Use the two spectra separately. Generate only the selected
            # full arms, each on its own private vertices.
            assert min(costs1[-1], costs2[-1]) >= D
            second = set(costs2)
            hit = next((x, D//2-target-s-x, r)
                       for s, r in available.items() for x in reversed(costs1)
                       if D//2-target-s-x in second)
            x, y, r = hit
            cycle = join(r, path(30, 1000+target, y, 'right'),
                         line(1000+target, 1000), path(1000, 0, x, 'left'))
            assert simple(cycle, True) and len(cycle)-1 == D//2
            attained += 1
            repeated += target == 0
    print('near and remote routes', total, 'dyadic closures', attained,
          'shared targets', repeated, 'length', D//2)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    check_return()
    check_parity()
    check_signatures()
    check_overlay()
    check_routes()
    print('PASS. Finite local tests only.')
