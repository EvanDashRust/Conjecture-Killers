"""Integer and graph controls for the local price tests. Python >=3.10.
Large integers represent sets of nonnegative integers by their bits.
"""
from itertools import combinations, product
import random


def bits(a):
    while a:
        b = a & -a
        yield b.bit_length()-1
        a ^= b


def transform(A, B):
    if A.bit_count() > B.bit_count():
        return transform(B, A)
    z = 0
    for i in bits(A):
        z |= B << i
    return z


def seg(a, b):
    assert 0 <= a <= b
    return ((1 << (b-a+1))-1) << a


def dense_window(mask, left, right, d):
    # Maximum of cardinality I - 2 count(A intersect I) over ALL windows.
    cost = z = 0
    for i in range(left, right+1):
        cost = max(0, cost + 1 - 2*((mask >> i) & 1))
        z = max(z, cost)
    return z <= 2*d


def test_star():
    E = {1, 2, 3, 4, 5, 9}
    assert {(x-y) % 16 for x in E for y in E} == set(range(16))
    assert not any((x+y) % 16 == 0 for x in E for y in E)
    checks = 0
    for m in [16, 17, 24, 32, 47, 64, 79, 112, 128, 255, 512, 1024]:
        q = 1 << ((m*m-1).bit_length())
        b = q//2-m-1
        p = m*q+b
        d = [16+next(t for t in range(16) if (t-x)%16 in E and (t+x)%16 in E)
             for x in range(m)]
        for i, j in combinations(range(m), 2):
            gap = j-i
            v = d[i]+d[j]+gap
            assert (v & (v-1)) and v % 16
            assert (max(d[i], d[j])+b+gap) < q
            assert 0 < gap <= 2*b+gap < q
            checks += 1
        if m <= 32:
            high = sum(seg(j*q, j*q+b) for j in range(1, m+1))
            menus = {v: high | (1 << v) for v in set(d)}
            for a in menus.values():
                assert dense_window(a, 1, p, q+m*m)
            # Independent bit-set addition, checking every reachable sum.
            masks = {(v, u): transform(menus[v], menus[u]) for v in menus for u in menus}
            powers = sum(1 << (1 << k) for k in range(2, (2*p+m).bit_length()))
            for i, j in combinations(range(m), 2):
                assert not ((masks[d[i], d[j]] << (j-i)) & powers)
            test = transform(masks[d[0], d[1]], menus[d[2]])
            assert (test & seg(3*q, 3*m*q+3*b)) == seg(3*q, 3*m*q+3*b)
    print("short stars: symbolic pair ranges", checks, "and exact sums through m=32")


def refill():
    rng = random.Random(640301)
    samples = deficits = triples = 0
    # Use the exact constants of the two-end interpolation; no extrapolation
    # from the small samples to the asymptotic graph is needed.
    for w in [24, 40, 61, 98]:
        t, h = 40*w, 40*w+1
        for _ in range(15):
            info = []
            for j in range(3):
                l = rng.randrange(1, 101)
                span = rng.randrange(3*t, 5*t)
                pat = rng.choice([0b0011, 0b0110, 0b1001, 0b1100])
                a = sum(1 << (l+i) for i in range(span+1) if pat >> (i%4) & 1)
                hwin = seg(0, h-1)
                assert min(((a >> (l+x)) & hwin).bit_count()
                           for x in range(span-t+1))*20 >= 10*h-w
                assert all(a & (15 << k) for k in range(l, l+span-2))
                for lower in [l, l+span-w]:
                    c = (a >> lower) & seg(0, w)
                    assert 20*c.bit_count() >= 10*(w+1)-w
                    assert {i%2 for i in bits(c)} == {0, 1}
                deficits += any(((a >> (l+x)) & hwin).bit_count()*2 < h for x in range(5))
                samples += 1
                info.append((span, l, a))
            info.sort(reverse=True)
            ((p, x, a), (q, y, b), (r, z, c)) = info
            ab = transform(a, b)
            core = (c & (seg(z, z+w) | seg(z+r-w, z+r)))
            abc = transform(ab, core)
            goal = seg(x+y+z+t+w, x+y+z+p+q+r-t-w)
            assert abc & goal == goal
            triples += 1
    print("odd window tests", samples, "failing exact half", deficits,
          "successful two-end triple fills", triples)


def lifts():
    import networkx as nx
    # Private serial slots may share rail endpoints. Enumerate all physical
    # simple cycles and compare with full sumsets of the simple skeleton cycles.
    rng = random.Random(64327)
    tests = projections = physical = 0
    for _ in range(64):
        g = nx.wheel_graph(5)
        X = nx.Graph()
        slots = {}
        internal = set()
        endpoints = set(g)
        k = len(g)
        for u, v in g.edges():
            menus = []
            node = u
            for j in range(rng.randint(1, 2)):
                if j == 0 and rng.random() < .5:
                    nxt = k
                    k += 1
                else:
                    nxt = v
                opts = sorted(set([rng.randint(1, 4), rng.randint(2, 5)]))
                if len(opts) == 2:
                    internal.add(sum(opts))
                menus.append(opts)
                for size in opts:
                    line = [node, *range(k, k+size-1), nxt]
                    k += size-1
                    nx.add_path(X, line)
                node = nxt
                if nxt == v:
                    break
            if node != v:
                X.add_edge(node, v)
                menus.append([1])
            slots[frozenset((u, v))] = {sum(vs) for vs in product(*menus)}
        got, predicted = {}, {}
        real_internal = set()
        for cycle in nx.simple_cycles(X):
            touched = [u for u in cycle if u in endpoints]
            if len(touched) <= 2:
                real_internal.add(len(cycle))
            else:
                assert len(touched) == len(set(touched))
                edges = frozenset(frozenset((a, b)) for a, b in zip(touched, touched[1:]+touched[:1]))
                got.setdefault(edges, set()).add(len(cycle))
            physical += 1
        for cyc in nx.simple_cycles(g):
            edges = frozenset(frozenset((a, b)) for a, b in zip(cyc, cyc[1:]+cyc[:1]))
            predicted[edges] = {sum(opts) for opts in product(*(slots[e] for e in edges))}
        assert got == predicted and real_internal == internal
        projections += len(predicted)
        tests += 1
    print("private serial geometry: expansions", tests, "skeleton cycles", projections,
          "physical cycles", physical)
    print("synthetic geometry only, no minimum-degree or dyadic-free claim")


if __name__ == "__main__":
    assert __debug__
    test_star()
    refill()
    lifts()
