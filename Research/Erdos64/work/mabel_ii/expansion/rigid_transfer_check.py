"""Exact finite tests for the rigid transfer. Artificial rails test paths only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

from serial_pressure_check import add, width

rng = Random(640155)
stats = Counter()


def bills():
    for _ in range(4000):
        c, gamma = F(1, rng.randint(4, 100)), F(1, rng.randint(2, 30))
        lam = F(rng.randint(1, 99), 100)
        eta = gamma*lam/16
        eps = theta = eta/8
        assert eps+theta < eta
        kap = F(1, rng.randint(3, 200))
        nu = min(kap/4, c*eta/16)
        r = c*nu/1000
        assert 48*r/c < nu/8
        assert c*eta-7*nu > 0
        for sigma in (c, F(1, 2), F(1)):
            assert (sigma-3*nu)*(1+eta-nu/4) >= sigma+c*eta-7*nu
        assert gamma*lam/16+2*(gamma*lam/16+eta)/gamma < lam/2
        stats["exact threshold tests"] += 1
        arities = [rng.randrange(1, 6) for _ in range(rng.randrange(1, 30))]
        arities += [1]*rng.randrange(1, 80)
        k = 1+sum(j-1 for j in arities)
        units = [rng.randrange(2, j+2) for j in arities]
        plain = arities.count(1)
        bill = sum(units)
        assert 0 <= bill-2*plain <= 3*(k-1)
        assert bill <= 2*len(arities)+k-1
        b = rng.randint(0, k)
        a = k-b
        A, B = a*rng.randint(10, 2000), b*rng.randint(1000, 1000000)
        p = A+B+bill
        lower = (1+eta)*B+(1+gamma)*A+2*a-theta*p
        assert lower >= (1+eta-theta)*p-(1+eta)*(2*len(arities)+b)
        stats["parallel tree bills"] += 1


def closure():
    menus = [{a+1 for a in range(7) if (1 << a) & mask}
             for mask in range(1, 128)]
    for A, B in product(menus, repeat=2):
        z = width(A)
        gap = max([0]+[y-x for x, y in zip(sorted(B), sorted(B)[1:])])
        if z < gap:
            continue
        T = {s+2 for s in add(A, B)}
        signed, start = -1000, 0
        for x in sorted(T):
            if x-1 not in T:
                start = x
            signed = max(signed, x-2*start)
        assert signed >= 2*z-max(A)+max(B)-2*min(B)-2
        stats["interval and gap tests"] += 1


def track(advances):
    n = len(advances)+1
    x = [0]
    for d in advances:
        x.append(x[-1]+d//2)
    graph = set()

    def path(u, v, length):
        w = [u]+[("private", u, v, length, i) for i in range(1, length)]+[v]
        for a, b in zip(w, w[1:]):
            assert frozenset((a, b)) not in graph
            graph.add(frozenset((a, b)))
        return w

    def check(w):
        assert len(set(w)) == len(w)-(w[0] == w[-1])
        assert all(frozenset((a, b)) in graph for a, b in zip(w, w[1:]))

    rails = [[path((s, i), (s, i+1), 1 if s == 0 else d-1)
              for i, d in enumerate(advances)] for s in range(2)]
    caps = [{k: path((0, i), (1, i), k) for k in (1, 4, 7)}
            for i in range(n)]

    def rail(side, i, j):
        return [(side, i)]+[v for t in rails[side][i:j] for v in t[1:]]

    for i, j in combinations(range(n), 2):
        for u, v in product(caps[i], caps[j]):
            cycle = (caps[i][u]+rail(1, i, j)[1:]+caps[j][v][-2::-1]
                     +rail(0, i, j)[-2::-1])
            check(cycle)
            assert cycle[0] == cycle[-1]
            assert len(cycle)-1 == u+v+2*(x[j]-x[i])
            stats["simple pair cycles"] += 1
    for k in range(1, n+1):
        for sites in combinations(range(n), k):
            side = 0
            w = [(0, sites[0])]
            for ix, i in enumerate(sites):
                if ix:
                    w += rail(side, sites[ix-1], i)[1:]
                w += caps[i][7][::1-2*side][1:]
                side = 1-side
            check(w)
            assert len(w)-1 >= 7*k
            stats["simple alternating paths"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    bills()
    closure()
    for v in product((2, 4, 8), repeat=4):
        track(v)
    for name, count in sorted(stats.items()):
        print(name, count)
