"""Local controls for unit_bin_core.md, remote_unit.md and nearby_chords.md.

Run with Python 3 and assertions enabled. Uses no third-party modules.
This does not test an asymptotic cutoff or enumerate hypothetical hosts.
"""
from itertools import combinations, permutations, product
from math import gcd
from random import Random
from sys import version_info


def flood(graph, v, omit):
    seen = {v}
    stack = [v]
    while stack:
        u = stack.pop()
        for w in graph[u] - seen - omit:
            stack.append(w)
            seen.add(w)
    return seen


def boundary_sets(graph, v, s, k):
    result = set()

    def step(inside, banned):
        if len(inside) > s or len(banned) > k:
            return
        frontier = set().union(*(graph[u] for u in inside)) - inside - banned
        if not frontier:
            t = frozenset(inside)
            assert t not in result
            result.add(t)
            return
        z = min(frontier)
        step(inside | {z}, banned)
        step(inside, banned | {z})

    step({v}, set())
    return result


def regions():
    # Independent deletion enumeration for every five-site graph.
    edges = list(combinations(range(5), 2))
    tested = total = 0
    for mask in range(1 << len(edges)):
        g = [set() for _ in range(5)]
        for j, (u, v) in enumerate(edges):
            if mask >> j & 1:
                g[u].add(v)
                g[v].add(u)
        for v in range(5):
            for k in range(4):
                all_regions = {frozenset(flood(g, v, set(omit)))
                               for j in range(k+1)
                               for omit in combinations(set(range(5)) - {v}, j)}
                for s in (1, 2, 3, 4, 5):
                    got = boundary_sets(g, v, s, k)
                    assert got == {t for t in all_regions if len(t) <= s}
                    assert len(got) <= (s+3)**3
                    total += len(got)
                    tested += 1
    print('connected-boundary comparisons', tested, 'sets', total)


def join(*parts):
    a = [parts[0][0]]
    for p in parts:
        assert p[0] == a[-1]
        a.extend(p[1:])
    assert len(a) == len(set(a))
    return a


def rail(name, s, t):
    d = 1 if s <= t else -1
    return [(name, x) for x in range(s, t+d, d)]


def edge(x, y, name, length):
    return [x] + [(name, i) for i in range(1, length)] + [y]


def flanks():
    # Two end bins, four distinct flanks and the actual central edge.
    layers = list(permutations(range(3)))
    count = 0
    for a, b, pl, pr, flip, cost in product(layers, layers, range(1, 5),
                                          range(1, 5), range(4), (1, 2)):
        left = ('s', 0)
        right = ('s', 1)
        routes = {}
        for i, x in enumerate(('u', 'v')):
            center = (x, 0)
            y1 = -pl if flip >> i & 1 else pr
            y2 = pr if flip >> i & 1 else -pl
            routes['p', x] = join(edge(left, ('A', a[0]), 'sa', cost),
                                  rail('A', a[0], a[i+1]),
                                  edge(('A', a[i+1]), (x, y1), 'ap'+x, 3+2*i),
                                  rail(x, y1, 0))
            routes['q', x] = join(edge(right, ('B', b[0]), 'sb', cost),
                                  rail('B', b[0], b[i+1]),
                                  edge(('B', b[i+1]), (x, y2), 'bq'+x, 4+i),
                                  rail(x, y2, 0))
            assert routes['p', x][-1] == routes['q', x][-1] == center
        prices = []
        for x, y in [('u', 'u'), ('v', 'v'), ('u', 'v'), ('v', 'u')]:
            middle = [(x, 0)] if x == y else edge((x, 0), (y, 0), 'uv', cost)
            p = join(routes['p', x], middle, routes['q', y][::-1])
            assert p[0] == left and p[-1] == right
            prices.append(len(p)-1)
        assert sum(prices[2:]) - sum(prices[:2]) == 2*cost
        assert 2*cost % gcd(*(n-prices[0] for n in prices)) == 0
        count += 1
    print('four-route physical flank systems', count)


def triples():
    n = 0
    for x, y, flip, cost in product(combinations(range(12), 3),
                                   combinations(range(9), 3),
                                   (0, 1), (1, 2)):
        y = y[::-1] if flip else y
        def saving(i, j):
            return x[j]-x[i]-2*cost-abs(y[j]-y[i])
        s = saving(0, 2), saving(0, 1), saving(1, 2)
        assert s[0]-s[1]-s[2] == 2*cost
        assert 2*cost % gcd(*s) == 0
        n += 1
    print('monotone triples', n)

def prices():
    rng = Random(6405)
    counts = [0]*3
    valid = 0
    for _ in range(180000):
        D = 1 << rng.randrange(6, 11)
        s = rng.randrange(4, D//8+1)
        q = rng.randrange(1, min(16, s))
        u = rng.randrange(s//4+1)
        if s-u < q:
            continue
        v = u + q*rng.randrange(1, (s-u)//q+1)
        b = rng.randrange(1, v-u+1)
        if b+u >= v:
            continue
        g = rng.randrange(1, v-u+1)
        bi = rng.randrange(D, 2*D)
        bj = rng.randrange(D, 2*D)
        # Bias toward both boundaries and the unknown position of the run.
        pi = rng.choice((1, bi-q+1, rng.randrange(1, bi-q+2),
                         max(1, D-s+rng.randrange(-3, 4))))
        pj = bj-q+1
        if pi+q-1 > bi:
            continue
        if not (s <= 2*D-pi or s >= 4*max(2*D-pi, 2*D-pj)):
            continue
        minimum = pi+s-v+b
        maximum = pi+q-1+s-u+bj
        target = next(d for d in (D, 2*D, 4*D) if minimum <= d <= maximum)
        # Give j just the progression from b in steps g, appending bj.
        # Search that progression arithmetically for the first possible y.
        lo = target-(pi+q-1+s-u)
        y = min(bj, b+g*max(0, (lo-b+g-1)//g))
        offset = target-y-(pi+s-v)
        assert 0 <= offset < v-u+q
        r = v-q*(offset//q)
        x = pi+offset % q
        assert u <= r <= v and (r-u) % q == 0
        assert pi <= x < pi+q and b <= y <= bj
        assert x+s-r+y == target
        counts[(target//D).bit_length()-1] += 1
        valid += 1
    assert min(counts) > 0
    print('run positions, seed 6405', valid, 'hits at D,2D,4D', counts)


def pooling():
    # Record a chord on a separate packing path at each index. A block
    # can count edges associated with scales different from its own.
    rng = Random(6464)
    tests = bad = total = 0
    for n in range(80, 240):
        cards = []
        for b in range(n-2):
            if rng.randrange(3):
                continue
            t = 1 << rng.randrange(2, 7)
            r = min(n, (b//t+1)*t)
            if b+2 >= r:
                continue
            cards.append((b, rng.randrange(b+2, r), t))
        for a in range(1, 8):
            sparse = {(b//t*t, t) for b, _, t in cards
                      if 32*sum(b//t*t <= x < y < (b//t+1)*t
                                for x, y, _ in cards) < a*t}
            roots = [(l, t) for l, t in sparse
                     if not any(i <= l and l+t <= i+j and j > t
                                for i, j in sparse)]
            assert all(i+j <= l or l+t <= i for (l,t), (i,j) in combinations(roots, 2))
            lost = sum((b//t*t,t) in sparse for b, _, t in cards)
            assert 32*lost <= a*sum(t for _,t in roots)
            assert sum(t for _, t in roots) <= n+63
            bad += lost
            total += len(cards)
            tests += 1
    print('nested block tests, seed 6464', tests, 'discarded', bad, 'of', total)


def budgets():
    # Strict inequalities between exponents only. Hidden constants are not tested.
    assert 312+1+2*3+2 == 321 < 2000
    assert 2+3+1 == 6
    assert 6 + 3*3 == 15
    assert 100+15 < 130 and 100-9*6 > 40
    assert 20+15 < 3*20 and 3*20+4 < 130
    checked = 0
    for j, k in product((1, 4, 116, 500, 1000000), repeat=2):
        r = 10*(j+k+10)
        p = 100*(4*r+j+10)
        assert r > k and r > 2*j
        assert p-r-j-3 > r+2*r+j+8
        checked += 1
    print('power budgets and', checked, 'remote exponent pairs')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print('Python', '.'.join(map(str, version_info[:3])))
    regions()
    flanks()
    triples()
    prices()
    pooling()
    budgets()
    print('PASS. Local controls only.')
