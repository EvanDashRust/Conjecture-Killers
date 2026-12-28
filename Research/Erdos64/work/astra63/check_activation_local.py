"""Exact controls on simple incidence groups and weighted two-exit turns."""
from itertools import combinations, product
from collections import Counter
from random import Random


def features(n, edges):
    nbr = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        nbr[u].append((i, v))
        nbr[v].append((i, u))
    paths = {}
    cycles = set()

    def extend(start, path, used):
        end = path[-1]
        if start < end:
            paths.setdefault((start, end), set()).add(used)
        for i, z in nbr[end]:
            if z == start and len(path) >= 3:
                cycles.add(used | 1 << i)
            if z not in path:
                extend(start, path+(z,), used | 1 << i)

    for v in range(n):
        extend(v, (v,), 0)
    return nbr, paths, cycles


def groups(nbr, cycles, t, v):
    pair = {i: 1 << i for i, _ in nbr[v]}
    # Transitive closure by saturation of the local incidence sets.
    for _ in range(len(pair)):
        for c in cycles:
            if c.bit_count() <= t:
                near = [i for i in pair if c >> i & 1]
                if near:
                    a, b = near
                    pair[a] = pair[b] = pair[a] | pair[b]
    return set(pair.values())


def price_tests(n, e, paths, rng, count):
    def cost(mask, prices):
        return sum(p for j, p in enumerate(prices) if mask >> j & 1)
    # Exact unit, zero-excess, and positive-excess upper costs.
    menus = [(1, 1), (3, 6), (14, 33)]
    orders = product(menus, repeat=e) if n <= 4 else (
        [rng.choice(menus) for _ in range(e)] for _ in range(8))
    for order in orders:
        d, b = zip(*order)
        bare = sum(1 << j for j, x in enumerate(b) if x == 1)
        p = {}
        for ends, opts in paths.items():
            lo = min(cost(c, d) for c in opts)
            hi = max(cost(c, b) for c in opts)
            charge = min((c & bare).bit_count() for c in opts)
            assert hi >= 2*lo-charge
            p[ends] = lo, hi
            count['two-exit'] += 1
        for (u, v), (_, hi) in p.items():
            for z in range(n):
                if z != u and z != v:
                    first = p[tuple(sorted((u, z)))][0]
                    last = p[tuple(sorted((z, v)))][0]
                    assert hi >= first+last
                    count['third-exit'] += 1


def certify(n, edges):
    V = set(range(n))
    failures = [frozenset(S) for k in range(3)
                for S in combinations(sorted(V), k)]

    def connected(nbr, x, y, missing):
        todo = [x]
        reached = {x}
        for q in todo:
            if q == y:
                return True
            for v in nbr[q]:
                if v not in reached and v not in missing:
                    todo.append(v)
                    reached.add(v)
        return False

    out = {v: set() for v in V}
    tests = 0
    for x, y in edges:
        if any(x not in h and y not in h and not connected(out, x, y, h)
               for h in failures):
            out[x].add(y)
            out[y].add(x)
    for x, y in edges:
        for h in failures:
            if x not in h and y not in h:
                assert connected(out, x, y, h)
                tests += 1
    size = sum(map(len, out.values())) // 2
    assert 4*size <= 27*n
    return len(edges)-size, tests


def deletion_checks():
    rng = Random(2103)
    saved = verified = 0
    for n in range(5, 18):
        e = list(combinations(range(n), 2))
        for i in range(4):
            rng.shuffle(e)
            a, b = certify(n, e[:len(e)*(i+1)//4])
            saved += a
            verified += b
    print('preserved pair tests', verified, 'dropped edges', saved)


def main():
    deletion_checks()
    rng = Random(6421)
    counts = Counter()
    for n in range(3, 6):
        edges = list(combinations(range(n), 2))
        for mask in range(1, 1 << len(edges)):
            E = [x for i, x in enumerate(edges) if mask >> i & 1]
            nbr, paths, cycles = features(n, E)
            m = len(E)
            # Every single edge and every pair of distinct edges share
            # a simple cycle iff this connected graph is one nonbridge block.
            if len(paths) == n*(n-1)//2 and all(
                    any(c & a == a for c in cycles)
                    for i in range(m) for j in range(i, m)
                    for a in [(1 << i) | (1 << j)]):
                price_tests(n, m, paths, rng, counts)
            for t in range(3, n+1):
                for v in range(n):
                    for group in groups(nbr, cycles, t, v):
                        # Keeping a single incidence of a group cannot
                        # create a short cycle through that incidence.
                        for i, _ in nbr[v]:
                            if group >> i & 1:
                                kept = group ^ (1 << i)
                                assert not any(c >> i & 1 and not c & kept and
                                               c.bit_count() <= t for c in cycles)
                                counts['crossings'] += 1
                        # A link attaining one member of a local group on
                        # a short cycle activates all other members.
                        for f in range(m):
                            for c in cycles:
                                if not (c & group and c >> f & 1):
                                    continue
                                assert all(any(a >> f & 1 and a >> i & 1 and
                                               a.bit_count() <= c.bit_count()+t*len(nbr[v])
                                               for a in cycles)
                                           for i in range(m) if group >> i & 1)
                                counts['spread'] += 1
    print('labelled through five sites', dict(counts))
    for p in range(4, 401):
        assert (p-1)//2 >= p/4
        for r in range(25):
            for s in range(1, 21):
                B = (4*r+1+s)*p
                W = 20*(4*r+1+s)
                assert W*((p-1)//2)-3*B >= 2*B
    for t in range(1, 10001):
        assert 311+567*(2*t+1) <= 2012*t
        assert 2100*10000*t + (4200*t+1)*4200 < 4200*10000*t
        # Common denominator 10**6 * t in the hub transfer.
        assert 7 + 12600*t + 126000*t < 10**6*t
    print('projection thresholds', 397*25*20)
    print('distance and deletion constants', 10000)


if __name__ == '__main__':
    assert __debug__
    main()
