"""Independent finite controls for boundary_certificate and closed_region_cutoff.

Only tests finite accounting and the indicated arithmetic inequalities.
No outer parameter search, LP optimum or order bound is claimed.
Run with Python 3.10+ and assertions enabled.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations

assert __debug__
counts = Counter()
R = 6
prices = (2, 4, 8)
assert all(3*j-2 > j*(j-1)//2 for j in range(1, R+1))
# A C4-free one-defect graph on j sites would need at least
# 3j-2 unordered neighbor pairs, all distinct. Row 3 is automatic here.


def graph(n, edges):
    g = [set() for _ in range(n)]
    for i, j in edges:
        assert i != j and j not in g[i]
        g[i].add(j)
        g[j].add(i)
    return g


def parts(U):
    U = tuple(U)
    for k in range(1, len(U)+1):
        for subset in combinations(U, k):
            yield set(subset)


def boundary(g, U):
    return set().union(*(g[v] for v in U)) - U


def ball(g, vertices, center, radius):
    seen = {center}
    layer = seen.copy()
    for _ in range(radius):
        layer = (boundary(g, layer) & vertices) - seen
        if not layer:
            break
        seen.update(layer)
    return seen


def paths(g, starts, allowed, length, ends):
    # All ends distinct. Interior vertices must be in allowed.
    def visit(p, k):
        if k == 1:
            for v in sorted((g[p[-1]] & ends) - set(p)):
                if v > p[0]:
                    yield p+(v,)
            return
        for v in sorted((g[p[-1]] & allowed) - set(p)):
            yield from visit(p+(v,), k-1)

    for v in sorted(starts):
        yield from visit((v,), length)


def transport_record(g, sites, labels, start, other, radius):
    # Use original vertex names here, a refinement of isomorphism types.
    B = ball(g, sites, start, radius)
    assert other in B
    return (start, other, tuple((v, labels[v], tuple(sorted(g[v] & B)))
                                for v in sorted(B)))


def check(g, Z, rho):
    n, a = len(g), 2
    all_sites = set(range(n))
    base = all_sites - Z
    deg = list(map(len, g))
    assert all(deg[x] >= 3 for x in base)
    assert sum(deg) <= 2*a*n
    assert all(len(g[u] & g[v]) < 2 for u, v in combinations(range(n), 2))
    # Custom large controls are trees or unicyclic with a unique odd cycle.
    # For orders <= 6 the preceding pair test excludes every dyadic.
    eligible = {x for x in base if not g[x] & Z}
    if len(eligible) <= 13:
        for U in parts(eligible):
            assert len(boundary(g, U)) > rho*len(U)
    else:
        assert rho*n < 1 and Z and len(ball(g, all_sites, 0, n)) == n

    histogram = Counter(deg[x] for x in base)
    assert sum(k*v for k, v in histogram.items()) <= 2*a*n
    counts['instances'] += 1

    # A useful check of the closed-star damage split on all small graphs.
    def cost(S):
        return sum(v in Z or bool(g[v]-S) for v in S)

    if n <= 6:
        for W in parts(all_sites):
            for U in parts(W):
                Y = boundary(g, U) & W
                assert cost(U | Y)+cost(W-U) <= cost(W)+2*len(Y)
                counts['closed-star splits'] += 1

    for d in range(3, R+1):
        F = {v for v in base if deg[v] <= d}
        Y = all_sites-F
        assert len(Y)-len(Z) <= Fraction(2*a*n, d+1)
        assert Counter(deg[v] for v in F) == Counter(
            {j: histogram[j] for j in range(3, d+1)})
        mark = {v for v in F if g[v] & Y}
        flags = {}
        for p in prices:
            used, pairs = set(), set()
            for P in paths(g, Y, F, p, Y):
                if used.isdisjoint(P[1:-1]):
                    assert (P[0], P[-1]) not in pairs
                    pairs.add((P[0], P[-1]))
                    used.update(P[1:-1])
            assert len(used) == (p-1)*len(pairs)
            assert len(used) <= a*(p-1)*len(Y)
            if p == 2:
                assert used == {x for x in F if len(g[x] & Y) >= 2}
            else:
                for P in paths(g, mark, F, p-2, mark):
                    assert used.intersection(P)
                    counts[f'price {p} marked paths'] += 1
            flags[p] = used
            counts[f'price {p} openings'] += len(pairs)

        labels = {v: (deg[v], v in mark,
                      tuple(p for p in prices if v in flags[p])) for v in F}
        counts['degree tables'] += 1
        for depth in range(1, R+1):
            far = {v for v in F if not ball(g, F, v, depth-1) & mark}
            actual = {v for v in F if not ball(g, all_sites, v, depth) & Y}
            assert far == actual
            assert len(far)*(1+rho)**depth <= len(F)
            counts['tail rows'] += 1
        if n > 6 or n == 6 and base:
            forward, backward = Counter(), Counter()
            for v in F:
                local = ball(g, F, v, R)
                for r in range(R//2+1):
                    for u in ball(g, local, v, r):
                        forward[transport_record(g, local, labels, v, u, r)] += 1
                        backward[transport_record(g, local, labels, u, v, r)] += 1
                        counts['transport terms'] += 1
            assert forward == backward

def test_small():
    for n in range(1, 7):
        E = list(combinations(range(n), 2))
        for mask in range(1 << len(E)):
            g = graph(n, (e for j, e in enumerate(E) if mask & (1 << j)))
            if any(len(g[u] & g[v]) > 1 for u, v in E):
                continue
            required = {v for v in range(n) if len(g[v]) < 3}
            optional = set(range(n))-required
            check(g, required, Fraction(1, n+1))
            for extra in parts(optional):
                check(g, required | extra, Fraction(1, n+1))


def test_layers():
    # Subcubic and higher degree trees with several nontrivial cutoffs.
    # A cycle at level zero, when present, is the only cycle and is odd.
    for cycle_size in (0, 3, 5, 7, 9):
        for branch in (2, 3, 4):
            root_count = max(cycle_size, 1)
            E = [(u, (u+1) % cycle_size) for u in range(cycle_size)]
            layer = list(range(root_count))
            n = root_count
            for depth in range(4):
                next_layer = []
                for v in layer:
                    k = (branch if depth == 1 else
                         3 if depth == 0 and not cycle_size else
                         1 if depth == 0 else 2)
                    for _ in range(k):
                        E.append((v, n))
                        next_layer.append(n)
                        n += 1
                layer = next_layer
            g = graph(n, E)
            assert len(E) == n-1+bool(cycle_size)
            check(g, set(layer), Fraction(1, n+1))


def test_thresholds():
    for s in (128, 129, 255, 256, 257, 1000, 100000, 1 << 40):
        for d in (3, 1024, 1 << 80, s**5):
            T = max(1 << 70, s**4, d)
            for L in (T, T+7, T**2):
                r = 100*s*(L+2)
                h = (40*r*r).bit_length()
                assert L >= d and L >= s**4
                assert (1 << 71) <= r <= L**2
                assert L-2 >= 1000*r.bit_length()
                assert h <= 5*(L.bit_length()-1)
                assert 2*s*h < L
                assert (1+20*r*r*d)*r**325 < r**330
                assert 2*r**330 < r**490
                assert s > 6*(2*s*s).bit_length()
                assert Fraction(1, 2) > Fraction(1, s)+Fraction(1, 6)
                assert 3*(Fraction(1, s**3)+Fraction(1, s*s*6)) < 1
                counts['arithmetic instances'] += 1


if __name__ == '__main__':
    test_small()
    test_layers()
    test_thresholds()
    for key, value in sorted(counts.items()):
        print(key, value)
    print('PASS finite accounting only, no certificate radius or M computed.')
