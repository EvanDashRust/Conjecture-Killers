"""Controls for truncated_potential.md. Python 3.10+, standard library, -B.

The priced tests share only the three price inputs and the rank-window
selector with the previous checker. DFS, path construction, arithmetic
and every physical retention test are separate implementations.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from sys import version_info
from check_rung_differences import prices, rectangles


def plus(a, b):
    return {x + y for x in a for y in b}


def difference(a):
    return {x - y for x in a for y in a}


@lru_cache(8192)
def band(k):
    lo, hi = 2 * min(k), 2 * max(k)
    return frozenset(t for t in plus(plus(k, k), difference(k)) if lo <= t <= hi)


def charge(k, x, y, m, tally, child=None):
    x, y = sorted((x, y))
    b = max(k)
    assert x in k and y in k
    a = {v for v in k if v >= x+y-b}
    diff = difference(a)
    q = len(diff)-1
    assert m <= 23*q
    assert max(diff) <= 2*b-x-y <= 2*(b-x)
    generated = {2*b-t for t in diff if t >= 0}
    parent = band(k)
    assert generated <= parent
    fresh = generated - {2*x}
    assert min(fresh, default=2*b+1) > 2*x
    assert 2*len(fresh) >= q and 46*len(fresh) >= m
    tally['cuts'] += 1
    tally['restricted'] += a != k
    tally['endpoint'] += 2*x in generated and x < b
    if child is not None:
        assert child <= k and max(child) == x
        cb = band(child)
        assert cb <= parent and not fresh & cb
        assert len(parent)-len(cb) >= len(fresh)
        assert 46*(len(parent)-len(cb)) >= m
    return a, q


def routes(g, s, t, allowed):
    # Bit i denotes the actual vertex i. Stop on first reaching t.
    stack = [(s, 1 << s, 0)]
    while stack:
        i, used, p = stack.pop()
        for j, cost in g[i].items():
            if not (allowed >> j & 1) or used >> j & 1:
                continue
            if j == t:
                yield used ^ (1 << s), p+cost  # open support, price
            else:
                stack.append((j, used | (1 << j), p+cost))


def priced(order, scheme, tally, full=True):
    m = len(order)
    lengths = prices(m, scheme)
    s, t = 2*m, 2*m+1
    rail = [[s, *range(m), t], [s, *(m+j for j in order), t]]
    g = [{} for _ in range(t+1)]

    def edge(i, j, p):
        assert i != j and j not in g[i] and p > 0
        g[i][j] = g[j][i] = p

    for side, walk in enumerate(rail):
        for i, j, w in zip(walk, walk[1:], lengths[side]):
            edge(i, j, w)
    for i, w in enumerate(lengths[2]):
        edge(i, i+m, w)
    x, y = map(sum, lengths[:2])
    k = frozenset(p for _, p in routes(g, s, t, (1 << (t+1))-1)) if full else None
    if full:
        a, q = charge(k, x, y, m, tally)
        assert m <= 3*(2*max(k)-x-y)

    def walk(start, changes):
        # A singleton means one forward switch. A pair means a detour
        # returning to the current rail. Sort only on that current rail.
        side, path = start, [s]

        def along(v):
            r = rail[side]
            l, h = r.index(path[-1]), r.index(v)
            step = 1 if l <= h else -1
            path.extend(r[pos] for pos in range(l+step, h+step, step))

        for change in changes:
            for i in sorted(change, key=lambda j: rail[side].index(j+m*side)):
                along(i+m*side)
                side ^= 1
                path.append(i+m*side)
        along(t)
        assert len(path) == len(set(path))
        p = sum(g[i][j] for i, j in zip(path, path[1:]))
        if full:
            assert p in a
        return p

    def twins(changes):
        p, r = (walk(side, changes) for side in (0, 1))
        assert p+r == x+y+2*sum(lengths[2][i] for c in changes for i in c)
        tally['paired'] += 1
        return p, r

    # Includes m=1, and also tests every single switch in scrambled orders.
    for j in range(m):
        assert len({x, y, *twins([(j,)])}) >= 2
    boxes, leaves = rectangles(list(order))
    obtained = set()
    for js in product(*(options for _, options in boxes)):
        p, _ = twins([(i, j) for (i, _), j in zip(boxes, js)])
        r, _ = twins([(j,) for j in js])
        obtained.add(p-r)
    assert len(obtained) >= 1+sum(len(J)-1 for _, J in boxes)
    inc = [v for leaf in leaves for v in leaf[::2]]
    assert inc == sorted(inc) == [v for v in order if v in inc]
    groups = [[], []]
    for pair in zip(inc[::2], inc[1::2]):
        p, r = twins([pair])
        assert p > x or r > y
        groups[int(p <= x)].append(pair)
    for side, pairs in enumerate(groups):
        prefix = [twins(pairs[:i])[side] for i in range(len(pairs)+1)]
        assert all(i < j for i, j in zip(prefix, prefix[1:]))
    if full:
        assert obtained <= difference(a)
        assert sum(map(len, leaves)) <= 5*q
        assert m-sum(map(len, leaves)) <= 18*q
    return len(obtained)


def members(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask -= bit


def flood(adj, start, allowed):
    reached = front = start & allowed
    while front:
        i = (front & -front).bit_length()-1
        front ^= 1 << i
        new = adj[i] & allowed & ~reached
        reached |= new
        front |= new
    return reached


def disjoint_count(adj, inside, p, r):
    # Enumerate rung supports independently of vertex cuts. Extend a
    # partial union by a new disjoint rung from the next starting tip.
    packing = {0: 0}
    for i in members(p):
        todo = [(i, 1 << i)]
        paths = set()
        while todo:
            v, seen = todo.pop()
            for w in members(adj[v] & inside & ~(seen | p)):
                used = seen | (1 << w)
                if r >> w & 1:
                    paths.add(used)
                else:
                    todo.append((w, used))
        for available, size in list(packing.items()):
            for h in paths:
                if not available & h:
                    k = available | h
                    packing[k] = max(packing.get(k, 0), size+1)
    return max(packing.values())


def nested(g, tally):
    t = len(g)-1
    poles = 1 | (1 << t)
    adj = [sum(1 << j for j in row) for row in g]

    @lru_cache(None)
    def explore(v):
        choices = list(routes(g, 0, t, v))
        k = frozenset(cost for _, cost in choices)
        inside = v ^ poles
        # All maximizing pairs, both orders at ties, modulo open supports
        # and prices (these determine the cut, even when paths differ).
        pairs = [(x+y, x, y, p, r)
                 for p, x in set(choices) for r, y in set(choices)
                 if x <= y and not p & r and (p or r)]
        total = max((item[0] for item in pairs), default=-1)
        depth = 0
        for value, x, y, p, r in pairs:
            if value != total or not p or not r:
                continue
            m = disjoint_count(adj, inside, p, r)
            if not m:
                continue
            certified = False
            for count in range(m+1):
                for sep in combinations(members(inside), count):
                    cut = sum(1 << i for i in sep)
                    reached = flood(adj, p, inside ^ cut)
                    if reached & r:
                        continue
                    assert count == m
                    certified = True
                    restored, labels = cut & ~r, cut & r
                    child = flood(adj, 1, reached | restored | poles)
                    assert (child & (p | poles)) == p | poles
                    assert not (child & r) and child < v
                    assert (restored | labels).bit_count() == m
                    for i in members(child & ~poles & ~restored):
                        assert not adj[i] & v & ~(child | labels)
                    ck, steps = explore(child)
                    charge(k, x, y, m, tally, ck)
                    depth = max(depth, steps+1)
                    tally['nested'] += steps > 0
                    tally['both'] += bool(labels and restored)
                    tally['offrail'] += bool(cut & ~(p | r))
                    tally['nonconstant'] += len(ck) > 1
            assert certified
        return k, depth

    return explore((1 << (t+1))-1)[1]


def all_graphs(n, scheme):
    # Fix terminals 0,n-1. Include disconnected inputs (only their
    # terminal component can matter). Unit graphs and private subdivisions.
    edges = list(combinations(range(n), 2))
    tally = Counter()
    histogram = Counter()
    for mask in range(1 << len(edges)):
        g = [{} for _ in range(n)]
        for h in members(mask):
            i, j = edges[h]
            g[i][j] = g[j][i] = 1 if not scheme else 1+(i*j+i+3*j) % 5
        histogram[nested(g, tally)] += 1
    print('labelled graphs', n, 'scheme', scheme, 'depth', sorted(histogram.items()))
    print('  positive cuts', sorted(tally.items()))
    assert histogram[2] > 0 and tally['both'] and tally['offrail'] and tally['nested']


def algebra():
    # Independent direct four-term check of the cached band. Exercise
    # translation, series, retention, and strict loss under loss of an end.
    sets = [frozenset(members(i)) for i in range(1, 1 << 7)]
    strict_tie = None
    for a in sets:
        assert band(a) == {v for i, j, k, l in product(a, repeat=4)
                           if 2*min(a) <= (v := i+j+k-l) <= 2*max(a)}
        for b in sets:
            assert plus(band(a), band(b)) <= band(frozenset(plus(a, b)))
            assert len(band(frozenset(plus(a, b)))) >= len(band(a))+len(band(b))-1
            if a < b:
                assert band(a) <= band(b)
                if min(a) != min(b) or max(a) != max(b):
                    assert band(a) < band(b)
                if band(a) == band(b) and not strict_tie:
                    strict_tie = sorted(a), sorted(b)
    assert strict_tie
    print('series ordered pairs', len(sets)**2, 'strict retention with unchanged band', strict_tie)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    algebra()
    tally = Counter()
    for n in range(1, 8):
        for order in permutations(range(n)):
            for scheme in range(3):
                priced(order, scheme, tally)
    print('priced hosts', sorted(tally.items()))
    assert tally['cuts'] == 17739
    # K4 with two disjoint 2-edge rails and the direct terminal edge.
    test = Counter()
    nested([{j: 1 for j in range(4) if j != i} for i in range(4)], test)
    assert test['endpoint']
    print('K4 endpoint equality', test['endpoint'])
    # Padding the 2-edge rails to length 4 with the same unit rung
    # and adding a unit terminal edge places 1 below the restricted band.
    padded = [{1: 2, 2: 2, 3: 1}, {0: 2, 2: 1, 3: 2},
              {0: 2, 1: 1, 3: 2}, {0: 1, 1: 2, 2: 2}]
    nested(padded, test)
    assert test['restricted']
    print('padded K4 strict band', test['restricted'])
    large = list(range(48))
    for j in (3, 14, 25, 36):
        large[j:j+3] = reversed(large[j:j+3])
    assert [priced(large, i, Counter(), False) for i in range(3)] == [5, 10, 9]
    print('48 rungs selected paths only, four paired windows, differences 5 10 9')
    for scheme in (0, 1):
        all_graphs(6, scheme)
    print('PASS')
