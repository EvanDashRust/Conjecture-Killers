"""Varying internal pairings in a binary order test. Standard library."""
from collections import Counter
from itertools import product
from math import comb

MATCH = [None, [(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]
A = [1, 1, 1, 3, 1, 1, 2, 2, 1, 1]
R = [1, 1, 1, 1, 1, 2, 2, 2, 2, 4]
THREE = [(1, 7), (1, 8), (2, 11), (2, 12), (3, 9), (3, 10)]
FOUR = [(3, 5), (3, 9)]


class Graph:
    def __init__(self):
        self.G = []

    def new(self):
        self.G.append(set())
        return len(self.G)-1

    def path(self, a, b, length):
        V = [a]+[self.new() for _ in range(length-1)]+[b]
        for u, v in zip(V, V[1:]):
            assert u != v and v not in self.G[u]
            self.G[u].add(v)
            self.G[v].add(u)
        return V

    def piece(self, lengths):
        inner = [self.new() for _ in range(4)]
        ports = [self.new() for _ in range(4)]
        for i in range(4):
            self.path(inner[i], ports[i], lengths[2*i])
            self.path(ports[i], inner[(i+1) % 4], lengths[2*i+1])
        self.path(inner[0], inner[2], lengths[8])
        self.path(inner[1], inner[3], lengths[9])
        return ports

    def routes(self, x, y):
        def rec(P):
            if P[-1] == y:
                yield P
            else:
                for z in sorted(self.G[P[-1]]-set(P)):
                    yield from rec(P+[z])
        return rec([x])

    def data(self, T):
        out = {}
        for j in [1, 2, 3]:
            (a, b), (c, d) = MATCH[j]
            for P in self.routes(T[a], T[b]):
                for Q in self.routes(T[c], T[d]):
                    if set(P).isdisjoint(Q):
                        out[j, len(P)+len(Q)-2] = (P, Q)
        return out


def polynomial(choices, h):
    result = [0]*(h+1)
    for r, a in choices:
        for i in range(h+1):
            if comb(a, i) % 2:
                result[i] ^= r
    return result


def profile(data):
    # Gaussian elimination in order of first nonzero two-bit block.
    top = max(a for _, a in data)
    rows = {}
    for choice in sorted(data):
        coeff = polynomial([choice], top)
        v = sum(r << (2*i) for i, r in enumerate(coeff))
        while v:
            k = v & -v
            if k not in rows:
                rows[k] = v
                break
            v ^= rows[k]
    spaces = {}
    for k, row in rows.items():
        d = (k.bit_length()-1)//2
        r = (row >> (2*d)) & 3
        S = spaces.setdefault(d, {0})
        S.update([x ^ r for x in S])
    return {d: sorted(S-{0}) for d, S in sorted(spaces.items())}


def local(lengths, prices):
    G = Graph()
    T = G.piece(lengths)
    data = G.data(T)
    assert sorted(data) == [(j, a) for j, L in enumerate(prices, 1) for a in L]
    for j in (1, 2, 3):
        assert all(h != 3 for h in profile([p for p in data if p[0] == j]))
    print('local prices', prices, 'order spaces', profile(data))
    return data


def carrier(t):
    G = Graph()
    T = [G.piece(R) for _ in range(t)]
    data = [G.data(U) for U in T]
    visits = ([(U[0], U[3]) for U in T]+[(U[1], U[2]) for U in T])
    connectors = [G.path(y, visits[(i+1) % len(visits)][0], 4-int(i == 0))
                  for i, (_, y) in enumerate(visits)]

    def joined(choices):
        route = {}
        paths = connectors+[P for i, item in enumerate(choices) for P in data[i][item]]
        for P in paths:
            for a, b in zip(P, P[1:]):
                assert b in G.G[a] and b not in route.setdefault(a, set())
                route[a].add(b)
                route.setdefault(b, set()).add(a)
        assert all(len(S) == 2 for S in route.values())
        start = T[0][0]
        order = [start]
        while True:
            v = min(route[order[-1]]-set(order[-2:-1]))
            if v == start:
                break
            assert v not in order
            order.append(v)
        if len(order) == len(route):
            return order
        return None

    parity = Counter()
    example = None
    systems = 0
    for choices in product(THREE, *([FOUR]*(t-1))):
        route = joined(choices)
        if route is None:
            continue
        length = len(route)
        assert length == 8*t-1+sum(a for _, a in choices)
        if length == 16*t:
            example = route
        parity[length] ^= 1
        systems += 1
    assert example is not None and len(set(example)) == 16*t
    odd = sorted(v for v in parity if parity[v])
    co = [sum(comb(v, j) for v in odd) % 2 for j in range(4*t)]
    assert co == [0]*(4*t-1)+[1]
    assert {v % (4*t) for v in odd} == set(range(4*t))
    print('t', t, 'connected tuples', systems, 'first order', 4*t-1,
          'odd totals', len(odd), 'simple physical length', len(example))
    if t == 2:
        print('one explicit cycle', example)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    D = local(A, [[5, 6, 8], [7, 9], [6, 7, 8]])
    for r, E in [(1, [(1, 5), (1, 6), (2, 7), (3, 7), (1, 8)]),
                 (2, [(1, 6), (3, 6), (2, 7), (1, 8), (3, 8), (2, 9)])]:
        assert set(E) <= D.keys() and polynomial(E, 3) == [0, 0, 0, r]
    D = local(R, [[6, 7, 8], [11, 12], [5, 9, 10]])
    for h, E in [(3, THREE), (4, FOUR)]:
        assert set(E) <= D.keys() and polynomial(E, h) == [0]*h+[3]
    for t in [2, 4, 8]:
        carrier(t)
