"""Measured scale reset and physical occurrence checks. Uses arbitrary hosts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random

import networkx as nx

rng = Random(42892)
counts = Counter()


def exposure_tests():
    for host in nx.graph_atlas_g():
        if len(host) < 3 or not nx.is_biconnected(host):
            continue
        vertices = set(host)
        cover = [(vertices, {min(host)})]
        for _ in range(4):
            new = []
            for S, old in cover:
                if len(S) <= 2:
                    new.append((S, old))
                    continue
                x = rng.randrange(1, 1 + len(S) // 2)
                A = set(rng.sample(sorted(S), x))
                B = S - A
                D = set(nx.node_boundary(host, A, B))
                if not (B - D):
                    new.append((S, old))
                    continue
                children = [(U, U & (old | D)) for U in [A | D, B]]
                assert sum(len(Z) for _, Z in children) <= len(old) + 2 * len(D)
                new.extend(children)
                counts["actual splits"] += 1
            cover = new
        mult = Counter(x for U, _ in cover for x in U)
        assert set(mult) == vertices
        assert sum(mult.values()) <= len(vertices) + sum(len(Z) for _, Z in cover)
        out = []
        for U, Z in cover:
            for x in U - Z:
                assert mult[x] == 1 and set(host[x]) <= U
            for V in nx.connected_components(host.subgraph(U)):
                J = host.subgraph(V)
                joints = set(nx.articulation_points(J))
                for T in nx.biconnected_components(J):
                    if len(T) < 3:
                        continue
                    y = (Z | joints) & T
                    assert len(y) <= len(Z & V)
                    assert all(set(host[x]) <= T for x in T - y)
                    out.append((T, y))
                    counts["blocks checked"] += 1
        for (A, Y), (B, Z) in combinations(out, 2):
            assert A & B <= Y & Z
            if A & B:
                counts["repeated block contacts"] += 1


def rate_tests():
    # Use gamma=1/4, epsilon=1/8. Scale values are compared by cubes.
    c = F(1, 128)
    h = 2**100
    k = 32*h
    C = h/c

    def cube(v, w):
        return F(v**3)/(k*w)**4

    for _ in range(4000):
        q = 2**rng.randrange(180, 300)
        r = q**4
        scale = 2**rng.randrange(40, 121)
        m = scale**4*r
        old_w = F(scale**3, k)
        old_b = rng.randrange(1, int(C*old_w))
        assert cube(m, old_w) == r**3
        T = r // rng.randrange(2, 10**12)
        assert m * old_b**8 * r**6 * T <= (C/k)**8 * m**8
        j = rng.randrange(2, scale*q + 1)
        ell = j**4
        v = rng.randrange(ell//2 + 1, ell + 1)
        b = rng.randrange(1, 1 + min(ell, j*j))
        theta = F(1, q**3*j) + c*b/ell
        assert theta <= 1
        w = max(F(2), v*theta/2)
        assert b <= C*w and w**4*r**3 >= F(v**3, 256)
        assert 64*cube(v, w) <= r**3
        u = rng.randrange(3, h*r)
        w2 = F(2)
        assert w2**4*r**3*h**4 >= u**3
        assert 64*cube(u, w2) <= r**3
        R = rng.randrange(1, r + 1)
        if cube(v, w) < R**3:
            assert F(v**3, R**3) < (k*w)**4
            assert (w/v)**4 > F(1, k**4 * R**3 * v)
            counts["stops"] += 1
        counts["central and small resets"] += 1
    for i in range(1, 300):
        gamma = F(i, 600)
        rho = 1-gamma
        assert 2-8*rho < -2
        assert 0 < gamma/2 < gamma
        a = (gamma+F(1, 2))/2
        assert gamma+rho/(rho/(a-gamma)) == a
        counts["summation exponents"] += 1


if __name__ == "__main__":
    exposure_tests()
    rate_tests()
    assert len(counts) == 6
    for key, val in sorted(counts.items()):
        print(key, val)
    print("OK")
