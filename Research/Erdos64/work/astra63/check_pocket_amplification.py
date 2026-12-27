"""Finite controls for pocket_amplification.md. Run with python -B."""
from itertools import combinations, product
from collections import Counter


def power(n):
    return n >= 4 and n & (n-1) == 0


def adjacency(n, edges):
    G = [set() for _ in range(n)]
    for i, j in edges:
        assert i != j and i not in G[j]
        G[i].add(j)
        G[j].add(i)
    return G


def paths(G, s, t):
    result = []
    def dfs(v, path):
        if v == t:
            result.append(path)
            return
        for u in G[v]:
            if u not in path:
                dfs(u, path+(u,))
    dfs(s, (s,))
    return result


def cycles(G):
    for s in range(len(G)):
        def dfs(v, path):
            for u in G[v]:
                if u == s and len(path) > 2 and path[1] < v:
                    yield path
                elif u > s and u not in path:
                    yield from dfs(u, path+(u,))
        yield from dfs(s, (s,))


def verify(K, a, b, count, parallel):
    n = len(K)
    assert sorted(i for i in range(n) if len(K[i]) == 2) == sorted((a, b))
    prices = [len(q)-1 for q in paths(K, a, b)]
    E = [(i*n+x, i*n+y) for i in range(count) for x in range(n)
         for y in K[x] if x < y]
    support = count*n
    if parallel:
        assert count == 3
        for i in range(count):
            E += [(support, i*n+a), (support+1, i*n+b)]
    else:
        E += [(i*n+b, (i+1) % count*n+a) for i in range(count)]
    G = adjacency(support+2*parallel, E)
    assert all(len(s) == 3 for s in G)
    actual = Counter()
    used = set()
    for C in cycles(G):
        actual[len(C)] += 1
        used.update(tuple(sorted((x, y))) for x, y in zip(C, C[1:]+C[:1]))
    assert len(used) == len(E)
    expected = Counter({z: count*m for z, m in Counter(map(len, cycles(K))).items()})
    if parallel:
        for x, y in product(prices, repeat=2):
            expected[x+y+4] += 3
    else:
        for q in product(prices, repeat=count):
            expected[sum(q)+count] += 1
    assert expected == actual
    return sum(actual.values())


# The fixtures have short dyadics. We verify exact formulae, not their exclusion.
K = adjacency(4, [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])
J = adjacency(8, [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (1, 4),
                  (4, 6), (4, 7), (5, 6), (5, 7), (6, 7)])
total = 0
for G, x, y in [(K, 0, 1), (J, 0, 5)]:
    for count in (3, 4):
        total += verify(G, x, y, count, False)
    total += verify(G, x, y, 3, True)
print("ring and three-copy cycles checked with multiplicities", total)
for d in range(1, 100001):
    D = 1 << ((d+1)*(2*d+1)).bit_length()
    r = D//(d+1)+1
    assert 3 <= r <= 4*d+3
    assert D < r*(d+1) <= r*(2*d+1) < 2*D
print("ring inequality at b=2d through d=100000")

# Direct check of both collisions by companion prices on small arbitrary menus.
T = 32
menus = [(1,)] + [(a,) for a in (4, 8)]
menus += [(a, b) for a, b in combinations(range(3, 16), 2) if power(a+b)]
menus += [(3, 5, 8), (4, 5, 11), (3, 5, 7, 9)]
tested = hits = 0
for d in range(1, 3*T):
    for q, r in product(menus, repeat=2):
        tested += 1
        p = 2*d
        actual = {x+y+p for x, y in product(q, r)}
        left = set(q) | {T-x for x in q}
        right = {p+x for x in r} | {p+T-x for x in r}
        if left & right:
            hits += 1
            assert any(power(s) for s in actual)
print("rung pair comparisons", tested, "collisions", hits)
print("all finite controls passed")
