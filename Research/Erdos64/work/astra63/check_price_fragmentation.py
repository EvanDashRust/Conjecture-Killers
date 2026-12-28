"""Independent finite tests for the expander and score interfaces."""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations
from random import Random


def distances(E, x, delete=None):
    nbr = {}
    for u, v in E:
        if delete not in (u, v):
            nbr.setdefault(u, []).append(v)
            nbr.setdefault(v, []).append(u)
    P = {x: [x]}
    todo = deque([x])
    while todo:
        v = todo.popleft()
        for w in nbr.get(v, []):
            if w not in P:
                P[w] = P[v]+[w]
                todo.append(w)
    return P


def expansion(n, E):
    return min(F(sum((u in S) != (v in S) for u, v in E), j)
               for j in range(1, n//2+1) for S in combinations(range(n), j))


def witness(n, E, e, f, count, brute):
    edges = []
    for i, (v, w) in enumerate(E):
        if i in (e, f):
            t = n+(i == f)
            edges += [(v, t), (w, t)]
        else:
            edges.append((v, w))
    first = distances(edges, n)[n+1]
    alternatives = [distances(edges, n, v)[n+1] for v in first[1:-1]]
    union = {tuple(sorted(edge)) for path in [first]+alternatives
             for edge in zip(path, path[1:])}
    assert all(n+1 in distances(union, n, v) for v in range(n))
    if brute:
        # Verify two internally disjoint paths in the assembled witness.
        interiors = []

        def extend(path, x):
            if x == n+1:
                interiors.append(set(path[1:-1]))
                return
            for u, v in union:
                if x in (u, v):
                    y = u+v-x
                    if y not in path:
                        extend(path+[y], y)

        extend([n], n)
        assert any(A.isdisjoint(B) for A, B in combinations(interiors, 2))
        count['direct disjointness'] += 1
    count['subdivided pairs'] += 1


def robust():
    rng = Random(6424)
    count = Counter()
    for n in range(3, 10):
        for index in range(16):
            E = list(combinations(range(n), 2))
            rng.shuffle(E)
            E = [e for e in E if e[1]-e[0] in (1, n-1) or rng.random() < 0.24]
            Delta = max(sum(x in e for e in E) for x in range(n))
            rho = min(F(1), expansion(n, E))
            for i, j in combinations(range(len(E)), 2):
                witness(n, E, i, j, count, n <= 6)
            edges = E[2:]
            for i, (u, v) in enumerate(E[:2]):
                edges += [(u, n+i), (v, n+i)]
            assert expansion(n+2, edges) >= rho/2
            for v in range(n+2):
                idx = {x: j for j, x in enumerate(i for i in range(n+2) if i != v)}
                kept = [(idx[x], idx[y]) for x, y in edges if v not in (x, y)]
                assert expansion(n+1, kept) >= rho/(4*Delta)
                count['one deletion'] += 1
    print('block tests', dict(count))


def cuts():
    ntest = 0
    for n in range(8, 130):
        for r in (F(1), F(1, 2), F(1, 3)):
            for Dloss in range(0, n//32+1):
                if 32*Dloss > n*r:
                    continue
                for old in range(0, 1+int(2*Dloss/r)):
                    q = old+(n-old)//2
                    a = n//2+1
                    if a <= q:
                        assert (n-q)*r > q*r/4+Dloss
                    ntest += 1
    print('pruning at half order', ntest)

    for s in range(1, 200):
        p = F(1, 2*(s+2))
        assert p*p*(1-(s-1)*p) >= F(1, 8*(s+2)**2)
    assert 6+15+2*6+48*6 < 400
    assert 15-6-4 > 0
    print('witness thinning and exponent checks passed')


if __name__ == '__main__':
    assert __debug__
    robust()
    cuts()
