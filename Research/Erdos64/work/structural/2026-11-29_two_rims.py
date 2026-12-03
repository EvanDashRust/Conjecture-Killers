"""Enumerate two- and four-spoke cycles exactly from the cyclic orders of the ports."""
from itertools import combinations
from math import gcd


def dyadic(x):
    return x >= 4 and x & (x - 1) == 0


def cycles2(pi, stride=None):
    n = len(pi)
    for i in range(n if stride is None else stride):
        for j in range(i + 1, n):
            a, b = j - i, (pi[j] - pi[i]) % n
            for aa in (a, n - a):
                for bb in (b, n - b):
                    yield aa + bb + 2, (i, j), (aa, bb)


def pairs(order, locations, n):
    for s in (0, 1):
        a, b, c, d = order[s:] + order[:s]
        yield frozenset((frozenset((a, b)), frozenset((c, d)))), (
            (locations[b] - locations[a]) % n,
            (locations[d] - locations[c]) % n)


def cycles4(pi, stride=None):
    n = len(pi)
    for i in range(n if stride is None else stride):
        for j, k, l in combinations(range(i + 1, n), 3):
            ports = i, j, k, l
            outer = list(pairs(ports, range(n), n))
            inner = list(pairs(tuple(sorted(ports, key=pi.__getitem__)), pi, n))
            for p, a in outer:
                for q, b in inner:
                    if p != q:
                        yield 4 + sum(a) + sum(b), ports, (a, b)


def periodic(g, m, k, phase, residues=None):
    n = g*m
    if residues is None: residues = range(g)
    assert gcd(k, m) == 1 and sorted(residues) == list(range(g))
    return tuple((g*(k*(i//g) + phase[i%g]) + residues[i%g]) % n for i in range(n))


if __name__ == '__main__':
    import sys
    for m in map(int, sys.argv[1:]):
        data = {}
        for c in range((m+1)//2+1):
            pi = periodic(2,m,1,(0,c))
            p2 = next((v for v in cycles2(pi,2) if dyadic(v[0])), None)
            if not p2:
                p4 = next((v for v in cycles4(pi,2) if dyadic(v[0])), None)
                data[c] = p4
        print(m, data, flush=True)
