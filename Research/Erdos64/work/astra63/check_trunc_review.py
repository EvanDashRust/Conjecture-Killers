"""Tiny independent controls for trunc_review.md, trunc_skeleton.md, bounded_spoke.md.
These check finite identities only. No 2811-order survey.
"""
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def power(n):
    return n > 0 and n & (n-1) == 0


def matchings(m):
    prices = [1 << j for j in range(1, m.bit_length())]
    candidates = sorted({v for a, b in product(prices, repeat=2)
                         for v in [b-a, 4*m-a-b] if v > 0 and not power(v)})
    # Direct collision test on all admissible gaps, independent of formulas.
    for d in range(3, 6*m):
        real = any(len({a, 4*m-a, d+b, d+4*m-b}) < 4
                   for a, b in product(prices, repeat=2))
        assert (d in candidates) == (real and not power(d))
    # Pack closed outer intervals in increasing order of their gaps.
    N = 6*m-1
    dp = [0]*(N+1)
    for d in candidates:
        score = 1+dp[d-1]
        if d < m:
            assert d+1-4*score >= (3 if power(d+2) else 5)
        else:
            assert 2*d >= 5*m and d+1 >= 3*score
        for n in range(d+1, N+1):
            dp[n] = max(dp[n], dp[n-d-1]+score)
    assert all(n >= 3*s for n, s in enumerate(dp))
    return dp[-1]


assert 2**8424 < 16848**600
assert 2**8425 > 16850**600
assert 2**8427 > 16854**600
print("threshold f(n)>6 from 8425; three equal pieces from 2809")
print("noncrossing maxima for M=1,...,256 powers", [matchings(1 << j) for j in range(9)])

# Test the deficit equality with high multiplicities and multiple links to Q.
rng = Random(2612811)
triple = 0
for rep in range(2000):
    k = 3 if rep % 2 else rng.randrange(1, 8)
    sites = [set(range(10*i, 10*i+rng.randrange(3, 10))) for i in range(k)]
    labels = set(range(100, 100+rng.randrange(1, 5)))
    anchors = sorted(range(110, 110+rng.randrange(2, 7)))
    edges = set()
    for i, P in enumerate(sites):
        contacts = rng.sample(anchors, rng.randrange(1, 3))
        if rep % 2:
            contacts = rng.sample(anchors, 2)
        for x, y in combinations(sorted(P), 2):
            if rng.random() < 0.45:
                edges.add((x, y))
        for x in P:
            for a in contacts:
                if rng.random() < 0.4:
                    edges.add((x, a))
        if rep % 2:
            for q, x in zip(sorted(labels), sorted(P)):
                edges.add((x, q))
        else:
            for x in P:
                for q in labels:
                    if rng.random() < .25:
                        edges.add((x, q))
    V = set.union(*sites) | labels | set(anchors)
    N = {x: set() for x in V}
    for x, y in edges:
        N[x].add(y)
        N[y].add(x)
    B = set.union(*sites)
    marks = {x for x in B if len(N[x]) < 3 or len(N[x] & labels) >= 2}
    masks = [set().union(*(N[x] & labels for x in P-marks)) for P in sites]
    Q = set.union(*masks)
    q1 = sum(sum(q in mask for mask in masks) < 3 for q in Q)
    if k == 3 and masks[0] == masks[1] == masks[2]:
        assert q1 == 0
        triple += 1
    U = B | Q | {a for a in anchors if len(N[a] & B) >= 2}
    cost = sum(max(0, 3-len(N[x] & U)) for x in U)
    assert cost <= 3*len(marks)+2*k+3*q1
print("deficit-union controls 2000, equal-mask triples", triple)


def outside(G, S):
    return set().union(*(G[x] for x in S))-S


def maximal_small(G, k):
    V = sorted(G)
    candidates = []
    for n in range(1, len(V)//2+1):
        for P in combinations(V, n):
            S = set(P)
            if len(outside(G, S)) <= k:
                candidates.append(S)
    parts = [S for S in candidates if not any(S < U for U in candidates)]
    for S in parts:
        assert len(outside(G, S)) == k
    for S, U in combinations(parts, 2):
        assert not S & U and not outside(G, S) & U
        assert outside(G, S) != outside(G, U)
    return parts


def skeleton_control(r):
    # Base complete graph with short hanging paths and two-contact ears.
    G = {i: set(range(8))-{i} for i in range(8)}
    def edge(x, y):
        G.setdefault(x, set()).add(y)
        G.setdefault(y, set()).add(x)
    edge(0, 8)
    edge(8, 9)
    edge(2, 10)
    edge(10, 3)
    edge(2, 11)
    edge(11, 3)
    edge(11, 12)
    edge(4, 13)
    edge(13, 5)
    if r & 1:
        G[2].remove(3)
        G[3].remove(2)
    if r & 2:
        G[4].remove(5)
        G[5].remove(4)
    F = maximal_small(G, 1)
    B = set(G)-set.union(*F)
    K = {x: G[x] & B for x in B}
    P = maximal_small(K, 2)
    A = B-set.union(*P)
    assert A == set(range(8))
    T = {x: G[x] & A for x in A}
    for S in P:
        x, y = sorted(outside(K, S))
        T[x].add(y)
        T[y].add(x)
    assert all(T[x] == A-{x} for x in A)
    assert {frozenset(p) for p in P} == {frozenset((10, 11)), frozenset((13,))}


for r in range(4):
    skeleton_control(r)
print("two-round skeleton controls 4")
print("finite controls passed")
