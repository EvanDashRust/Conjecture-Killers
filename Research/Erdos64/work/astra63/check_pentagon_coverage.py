"""Pentagon coverage checks. Standard library, Python 3.10+."""
from itertools import combinations, combinations_with_replacement
from collections import Counter


ORDER = ('A', 'B', 'C', 'D', 'G', 'T')
PRICES = {
    'A': {1, 4, 5}, 'B': {2, 3, 5, 6},
    'C': {2, 4, 5}, 'D': {3, 4, 6},
    'G': {1, 4}, 'T': {2, 3},
}
RING = [(i, (i+1) % 5) for i in range(5)]
X = RING+[(0, 5), (5, 6), (6, 2)]
Y = X+[(5, 7), (7, 3)]


def graph(E):
    G = [set() for _ in range(max(max(e) for e in E)+1)]
    for i, j in E:
        assert i not in G[j] and i != j
        G[i].add(j)
        G[j].add(i)
    return G


def paths(G, x, y):
    def rec(P):
        if P[-1] == y:
            yield len(P)-1
        else:
            for z in G[P[-1]]-set(P):
                yield from rec(P+[z])
    return set(rec([x]))


def tile(E):
    G = graph(E)
    lengths = {d+1 for u, v in E for d in paths(G, u, v) if d > 1}
    if E == Y:
        assert 8 in lengths
        return
    assert lengths <= {5, 6}
    B = [i for i, row in enumerate(G) if len(row) == 2]
    types = {}
    for i, j in combinations(B, 2):
        options = paths(G, i, j)
        (types[10*i+j],) = [k for k, v in PRICES.items() if v == options]
    print('piece order', len(G), 'types', sorted(types.items()))


def prices(W):
    S = {len(W)}
    for t in W:
        S = {x+y for x in S for y in PRICES[t]}
    return S


def hit(W):
    return any(k >= 4 and not k & (k-1) for k in prices(W))


def checks():
    tile(RING)
    tile(X)
    tile(Y)
    doubles = [a+b for a, b in combinations_with_replacement(ORDER, 2)
               if not hit(a+b)]
    assert doubles == ['AD', 'DG']
    print('parallel possibilities', doubles)
    tested = Counter()
    for n in range(3, 24):
        for x in range(n+1):
            for t in range(n-x+1):
                for c in range(min(1, n-x-t)+1):
                    for d in range(min(1-c, n-x-t-c)+1):
                        for a in range(x+1):
                            b = x-a
                            W = 'A'*a+'B'*b+'C'*c+'D'*d+'T'*t+'G'*(n-x-t-c-d)
                            H = prices(W)
                            first = 2*n+t+b+c+2*d
                            last = 5*n-t+a+2*b+c+2*d
                            assert min(H) == first and max(H) == last
                            if t >= 2:
                                assert len(H) == 1+last-first
                            if (t >= 2 and last >= 2*first-2) or (t == 1 and x+c+d) or (
                                    t == 0 and x+c+d >= 2) or (t == 2 and n >= 4):
                                assert any(not k & (k-1) for k in H)
                                tested[t if t < 2 else 2] += 1
    print('price tests by 0, 1, >=2 T turns', sorted(tested.items()))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    checks()
