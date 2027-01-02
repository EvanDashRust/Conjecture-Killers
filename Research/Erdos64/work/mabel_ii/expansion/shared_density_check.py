"""Finite checks for reflected stations, scaling and rail shortcuts."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from random import Random

import networkx as nx


rng = Random(20270702)
count = Counter()


def power(x):
    return x >= 4 and x & (x-1) == 0


def holes(m, S, M):
    D = max(min(A) for A in M.values())
    for i, j in combinations(S, 2):
        assert all(not power(a+b+abs(i-j)) for a in M[i] for b in M[j])
    for k in (1, 2, 4, 8):
        parts = defaultdict(list)
        for i in S:
            parts[i%k, min(M[i])%k].append(i)
        for (r, b), sites in parts.items():
            for i in sites:
                A = [x for x in M[i] if (x+b)%k == 0]
                for T in [1 << j for j in range(1, (2*m).bit_length())]:
                    B = sorted(x for x in A if x <= T)
                    for j, x in enumerate(B):
                        if j and B[j-1] == x-k:
                            continue
                        z = x
                        while z+k in B:
                            z += k
                        start = 2*T-z-1
                        last = 2*T-x-D
                        if start > last:
                            continue
                        excluded = [i+d for d in range(start, last+1) if d%k == 0]
                        assert all(i < h <= 5*m for h in excluded)
                        assert set(excluded).isdisjoint(sites)
                        assert k * len(excluded) >= z-x-D-2*k
                        if k == 1:
                            assert len(excluded) == z-x-D+2
                        count["right exclusions"] += 1


def scaled_lists():
    for _ in range(1500):
        d = rng.randint(1, 25)
        core = [d*rng.randint(1, 200) for _ in range(rng.randint(20, 100))]
        whole = core + [rng.randint(1, d*100) for _ in range(rng.randint(1, 4))]
        reduced = [x//d for x in whole if x%d == 0]
        n, m = len(whole), len(reduced)
        mu, mu1 = max(Counter(whole).values()), max(Counter(reduced).values())
        T, T1 = max(whole), max(reduced)
        assert 4*m >= 3*n and mu1 <= mu and d*T1 <= T
        assert F(m*m,mu1*T1) >= F(9*d*n*n,16*mu*T)
        assert F(mu1*T1*sum(reduced),m*m) >= 1
        count["divisor normalizations"] += 1
    for d in range(1, 15):
        for t in range(1, 45):
            X = [d*rng.randint(1, t+1) for _ in range(30)]
            Y = [x//d for x in X]
            def sums(A):
                output = 1
                for a in A:
                    output |= (output << a)
                return output
            c, v = sums(X), sums(Y)
            assert all(c >> (d*i) & 1 == v >> i & 1 for i in range(sum(Y)+1))
            count["subset sum restorations"] += 1


def shortcut(G, R):
    s, t = R[0], R[-1]
    P = nx.shortest_path(G, s, t)
    pos = {x:i for i,x in enumerate(R)}
    idx = [k for k,x in enumerate(P) if x in pos]
    intervals = []
    for i,j in zip(idx,idx[1:]):
        a,b = sorted((pos[P[i]],pos[P[j]]))
        Q = P[i:j+1] if pos[P[i]]==a else P[j:i-1:-1]
        if not Q:
            Q = P[i:j+1][::-1]
        intervals.append((a,b,Q))
    taken = []
    while intervals:
        a,b,Q = max(intervals, key=lambda item: item[1]-item[0])
        taken.append((a,b,Q))
        intervals = [(l,r,A) for l,r,A in intervals if b < l or r < a]
    taken.sort()
    assert 3*sum(b-a for a,b,_ in taken) >= len(R)-1
    positive = [(a,b,Q) for a,b,Q in taken if len(Q)-1 < b-a]
    assert sum(b-a-len(Q)+1 for a,b,Q in positive) >= F(len(R)-1,3)-len(P)+1
    for mask in range(1 << len(positive)):
        walk = list(R)
        decrement = 0
        for j,(a,b,Q) in reversed(list(enumerate(positive))):
            if mask >> j & 1:
                walk[a:b+1] = Q
                decrement += b-a-len(Q)+1
        assert nx.is_simple_path(G, walk) and len(walk)+decrement == len(R)
        count["actual shortcut substitutions"] += 1
    count["maximal span selections"] += 1


for n in range(11, 45):
    for _ in range(4):
        R = list(range(n))
        G = nx.path_graph(n)
        G.add_edges_from(rng.sample(list(nx.non_edges(G)), rng.randint(1,n)))
        shortcut(G, R)
for G in nx.graph_atlas_g():
    if len(G) >= 2 and nx.is_connected(G):
        a, b = rng.sample(sorted(G),2)
        for P in nx.all_simple_paths(G, a, b):
            shortcut(G, P)
for m in range(30, 201, 4):
    S = list(range(0, m, 24))
    # Arms in one short price band, well separated station clusters.
    # The following residue test admits prices 9,10,11 simultaneously.
    M = {i:{9,10,11} for i in S}
    holes(m, S, M)
    S = list(range(0,m,3))
    holes(m, S, {i:{3,6,9,12,15,18} for i in S})
    a = rng.randint(1,3)
    holes(m,[0],{0: set(range(a,m))})
scaled_lists()
for k in sorted(count):
    print(k,count[k])
