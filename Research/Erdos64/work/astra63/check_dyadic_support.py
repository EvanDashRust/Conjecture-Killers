"""Literal controls for dyadic_support.md. Python 3.10+, standard library."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random


def bits(z):
    while z:
        bit = z & -z
        yield bit.bit_length()-1
        z ^= bit


def incidence(n, edges):
    inc = [0]*n
    for i, (a, b) in enumerate(edges):
        assert a < b
        inc[a] |= 1 << i
        inc[b] |= 1 << i
    return inc


def basis(rows):
    pivot = {}
    for x in rows:
        while x:
            col = x & -x
            if col not in pivot:
                pivot[col] = x
                break
            x ^= pivot[col]
    return list(pivot.values())


def cycles(n, edges):
    # Eliminate in vertex space, tracking dependencies in edge space.
    pivot = {}
    result = []
    for i, (a, b) in enumerate(edges):
        v, z = (1 << a) | (1 << b), 1 << i
        while v:
            k = v & -v
            if k not in pivot:
                pivot[k] = v, z
                break
            w, y = pivot[k]
            v ^= w
            z ^= y
        if not v:
            result.append(z)
    return result


def gram_rank(A):
    return len(basis(sum(((x & y).bit_count() % 2) << j
                         for j, y in enumerate(A)) for x in A))


def span(A):
    s = [0]
    for x in A:
        s += [x ^ y for y in s]
    return s


def restriction(A, mask):
    lead = 0
    B = []
    for x in A:
        if (mask & x).bit_count() % 2:
            if not lead:
                lead = x
                continue
            x ^= lead
        B.append(x)
    return B


def retain(n, edges, p, preference):
    inc = incidence(n, edges)
    d = [x.bit_count() for x in inc]
    allowed = (1 << len(edges))-1
    k = sum(x//2 for x in d) - 3*p+1
    if k <= 0:
        return edges, 'all'
    start = min(preference, key=lambda v: d[v] != 2)
    available = {start}
    seen = set()
    while True:
        v = next(i for i in preference if i in available)
        available.remove(v)
        if d[v]//2 > k:
            cap = 2*(d[v]//2-k)+1
            for i in list(bits(allowed & inc[v]))[cap:]:
                allowed ^= 1 << i
            kind = 'partial' if seen else 'partial-first'
            break
        seen.add(v)
        allowed &= ~inc[v]
        k -= d[v]//2
        if not k:
            kind = 'exact'
            break
        for i in bits(inc[v]):
            available.update(edges[i])
        available -= seen
    return [edges[i] for i in bits(allowed)], kind


def tree_parities(n, edges):
    # Matrix-tree cofactors mod two via the physical endpoint Laplacian.
    adj = [set() for _ in range(n)]
    for v, w in edges:
        adj[v].add(w)
        adj[w].add(v)
    roots = set()
    seen = set()
    for v in range(n):
        if v in seen:
            continue
        roots.add(v)
        todo = {v}
        while todo:
            w = todo.pop()
            if w not in seen:
                seen.add(w)
                todo.update(adj[w]-seen)
    mask = sum(1 << i for i in seen-roots)
    lap = [sum(1 << u for u in adj[v]) + (len(adj[v]) % 2 << v)
           for v in range(n)]
    for v, w in edges:
        col = (1 << v) | (1 << w)
        yield int(len(basis((lap[i] ^ (col if i in (v, w) else 0)) & mask
                            for i in seen-roots)) == mask.bit_count())


stats = Counter()


def check(n, edges, preference, full=True):
    r = len(edges)-n+1
    assert len(set(edges)) == len(edges) and len(cycles(n, edges)) == r
    degrees = [x.bit_count() for x in incidence(n, edges)]
    b = degrees.count(2)
    assert min(degrees) >= 2 and b <= 2
    p = 1 << (r.bit_length()-1)
    J, kind = retain(n, edges, p, preference)
    stats[kind] += 1
    A = cycles(n, J)
    h = len(A)
    assert h >= min(r, 3*p-r-max(0, b-1)) >= p
    inc = incidence(n, J)
    cap = sum(x.bit_count()//2 for x in inc)
    assert cap < 3*p
    if not full:
        return
    U = span(A)
    assert len(U) == 1 << h
    assert all((v & x).bit_count() % 2 == 0 for v in inc for x in A)
    assert max(x.bit_count() for x in U) <= cap
    W = [x for x in U if x.bit_count() in (p, 2*p)]
    assert len(W) % 2 == 1 and len(W) >= (1 << (h-p+1))-1
    stats['enumerated'] += 1
    stats['words'] += len(U)
    if h == p:
        z = 0
        for x in W:
            z ^= x
        assert z == sum(a << i for i, a in enumerate(tree_parities(n, J)))
        stats['tree tests'] += len(J)
    L = restriction(A, (1 << len(J))-1)
    assert all(x.bit_count() % 2 == 0 for x in L)
    rho = gram_rank(L)
    if rho >= p:
        assert len(basis(W)) == len(L)
        stats['spanning'] += 1
    # Check the affine identity on each coordinate (p-2)-space for
    # these bases, with all translations modulo that space.
    for inds in combinations(range(len(L)), p-2):
        B = [L[i] for i in inds]
        D = span(B)
        det = int(gram_rank(B) == len(B))
        offsets = span([x for i, x in enumerate(L) if i not in inds])
        for a in offsets:
            assert sum((a ^ x).bit_count() % p == 0 for x in D) % 2 == det
        stats['affine tests'] += len(offsets)
        if not full or n > 6:
            break
    return p, rho, L, W, J


def small():
    sizes = Counter()
    for n in range(3, 7):
        pairs = list(combinations(range(n), 2))
        inc = incidence(n, pairs)
        for mask in range(1 << len(pairs)):
            d = [(x & mask).bit_count() for x in inc]
            if min(d) < 2 or d.count(2) > 2:
                continue
            edges = [pairs[i] for i in bits(mask)]
            if len(cycles(n, edges)) != len(edges)-n+1:
                continue
            check(n, edges, range(n))
            sizes[n] += 1
    print('eligible connected labelled graphs', dict(sorted(sizes.items())))
    print('small', sorted(stats.items()))


def trim():
    # A ring, a partial matching and a high vertex. Include bivalent
    # sites by omitting matching edges, or subdividing existing edges.
    stats.clear()
    rng = Random(64)
    trials = 0
    for p in [4, 8, 16, 32, 64]:
        for r in range(2*p-1, max(p-1, 2*p-7), -1):
            for d in range(3, min(r, 13)+1):
                a = 2*r-d
                unmatched = (a-d)//2
                if unmatched == 1:
                    continue
                edges = [(i, i+1) for i in range(a-1)] + [(0, a-1)]
                edges += [(i, a) for i in range(d)]
                edges += [(i, i+unmatched) for i in range(d, d+unmatched)]
                for b in [0, 1, 2]:
                    E = edges.copy()
                    for i in range(b):
                        v, w = E.pop(i)
                        E.extend([(v, a+1+i), (w, a+1+i)])
                    order = [a]+list(range(a))+list(range(a+1, a+1+b))
                    for t in range(3):
                        check(len(order), E, order, p <= 8 and t == 0)
                        trials += 1
                        rng.shuffle(order)
    assert all(stats[k] for k in ['partial', 'exact', 'partial-first', 'all'])
    print('connected deletion cases', trials, sorted(stats.items()))


def zero_fiber():
    paths = [[0, 2, 3, 1], [0, 4, 5, 1], [0, 6, 7, 1]]
    E = [tuple(sorted(pair)) for Q in paths for pair in zip(Q, Q[1:])]
    E += [(2, 4), (3, 5)]
    A = cycles(8, E)
    L = restriction(A, (1 << len(E))-1)
    D = [7 | (7 << 3), 7 | (7 << 6)]
    assert len(A) == 4 and len(L) == 3 and gram_rank(L) == gram_rank(D) == 2
    assert set(span(D)) <= set(span(L))
    weights = sorted(x.bit_count() for x in span(D))
    outside = sorted(x.bit_count() for x in set(span(L))-set(span(D)))
    assert weights == [0, 6, 6, 6] and outside == [4, 6, 8, 8]
    print('borderline p 4, zero fiber', weights, 'other coset', outside)


def cubic_control():
    # Two K3,3 end blocks with a subdivided edge and a K4 minus an edge.
    E = []
    for t in (0, 7):
        E += [(i+t, j+t) for i in range(3) for j in range(3, 6) if (i, j) != (0, 3)]
        E += [(t, t+6), (t+3, t+6)]
    E += [(i, j) for i, j in combinations(range(14, 18), 2) if (i, j) != (14, 15)]
    E += [(6, 14), (13, 15)]
    assert all(v.bit_count() == 3 for v in incidence(18, E))
    p, rho, L, W, J = check(18, E, range(18))
    assert J == E and p == 8 and rho == 8
    # A nonempty even support is simple exactly when its shortened
    # cycle code has rank one. Check this directly.
    def rank(x):
        return len(cycles(18, [E[i] for i in bits(x)]))
    dist = Counter((x.bit_count(), rank(x)) for x in W)
    assert all(k >= 2 for _, k in dist)
    assert len(basis(W)) == len(L)
    print('cubic n 18 p', p, 'alternating rank', rho, 'span', len(L),
          'witnesses by size and component count', sorted(dist.items()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    small()
    cubic_control()
    zero_fiber()
    trim()
