"""Finite controls for dyadic shifts, label times, path loads and ordinary gate cuts."""
from collections import Counter
from fractions import Fraction
import math
import random

import networkx as nx

rng = random.Random(8862)
C = Counter()


def cube_boundary():
    for m in range(1, 5):
        n = 2**m
        for mask in range(1 << n):
            a = mask.bit_count()
            neighbors = 0
            for i in range(n):
                if mask & (1 << i):
                    for j in range(m):
                        neighbors |= 1 << (i ^ (1 << j))
            boundary = (neighbors & ~mask).bit_count()
            assert m * (boundary*n)**2 >= (a*(n-a))**2
            C["exact cube boundary tests"] += 1
    for _ in range(7000):
        n = rng.randint(2, 10**7)
        y, z = rng.randrange(n+1), rng.randrange(n+1)
        a = Fraction(y+z, 2*n)
        b = a * (1-a)
        gap = Fraction(abs(y-z), n)
        m = rng.randint(2, 10**5)
        if gap**2 <= 2*b/m:
            assert m * (b - gap**2/4)**2 >= (m-1)*b*b
        else:
            assert m*gap**2 >= 4*b*b
        C["cube induction inequalities"] += 1
    for m in range(42, 10001):
        # K <= 2^((m-40)/2)/2, sufficient after squaring.
        assert 2**(m+42) > (16*10**6)**2 * m
        assert 10**10*m >= 2*10**8 * (m+3)
        C["cube parameter checks"] += 1


def arithmetic():
    for _ in range(6000):
        p = 1 << rng.randint(13, 50)
        b = Fraction(p*rng.randint(1, 999), 2500)
        x = p - 3*b/2
        assert x >= b
        u = int(b/100)
        if u == 0:
            continue
        time = x+rng.randint(-2*u, 2*u)
        A = b + rng.randint(-4*u, 4*u)
        shift = time + A + rng.randint(0, 2*u)
        # Extremal independent error test with all displacement allowance u.
        assert 4*A <= 10*(p-shift) <= 6*A
        C["dyadic rounding tests"] += 1
    for _ in range(1700):
        K = rng.randrange(1, 10**100)
        H = 10**6 * (2*K-1).bit_length()
        assert 1000*(2+10*K*H).bit_length() < H
        C["gap recursion checks"] += 1


def additive_cuts():
    for _ in range(350):
        n = rng.randrange(5, 19)
        G = nx.path_graph(n)
        for _ in range(rng.randrange(n)):
            G.add_edge(*rng.sample(range(n), 2))
        d = nx.shortest_path_length(G, 0, n-1)
        if d < 2:
            continue
        levels = nx.single_source_shortest_path_length(G, 0)
        j = rng.randint(0, 3)
        D = nx.DiGraph()
        for k in range(j+1):
            for a in G:
                for b in G[a]:
                    l = k+1+levels[a]-levels[b]
                    if l <= j:
                        D.add_edge((a,k), (b,l))
        assert nx.is_directed_acyclic_graph(D)
        for path in nx.all_simple_paths(G, 0, n-1, cutoff=d+j):
            P = [(v, i-levels[v]) for i, v in enumerate(path)]
            assert nx.is_simple_path(D, P)
            assert P[-1][1] <= j
            C["additive time lifts"] += 1
        for k in range(j+1):
            if (n-1,k) in D:
                for path in nx.all_simple_paths(D, (0,0), (n-1,k)):
                    assert len(path)-1 == d+k
                    C["directed time costs"] += 1


def physical():
    # Two rails. Oscillations of the second are in actual level order only
    # on the original geodesic. The second rail repeatedly doubles back.
    for _ in range(100):
        n = 189
        P = list(range(n+1))
        G = nx.path_graph(P)
        levels = [0]
        while levels[-1] < n:
            x = levels[-1]
            if rng.random() < .18 and x >= 3:
                levels.extend([x-1, x-2, x-1, x])
            levels.append(x+1)
        W = list(range(n+1, n+1+len(levels)))
        nx.add_path(G, W)
        for u, a in zip(W, levels):
            G.add_edge(u, a)
        f = nx.single_source_shortest_path_length(G, 0)
        assert all(f[u] == i for i, u in enumerate(P))
        ordered = {}
        for i, v in enumerate(W):
            ordered[f[v]] = i
        assert list(sorted(ordered, key=ordered.get)) == sorted(ordered)
        Q = W[15:-15]
        hits = {}
        for t in sorted(ordered):
            u = W[ordered[t]]
            if u not in Q:
                continue
            path = nx.shortest_path(G, P[t], u)
            if len(path) > 5:
                continue
            j = next(j for j, v in enumerate(path) if v in Q)
            i = max(i for i, v in enumerate(path[:j]) if v in P)
            seg = path[i:j+1]
            a = P.index(seg[0])
            s = Q.index(seg[-1])
            if s == 0 or s == len(Q)-1:
                continue
            assert abs(f[Q[s]] - t) <= 4 and abs(a - t) <= 4
            assert not set(seg[1:-1]) & (set(P) | set(Q))
            hits[t] = (seg, a, s)
            C["trimmed contacts"] += 1
        for _ in range(130):
            u, v = sorted(rng.sample(list(hits), 2))
            if v-u <= 8:
                continue
            p, a, s = hits[u]
            q, b, t = hits[v]
            assert a < b and s != t and set(p).isdisjoint(q)
            base = b-a+abs(s-t)+len(p)+len(q)-2
            inc = (1 << base.bit_length())-base
            if not 4*(b-a) <= 10*inc <= 6*(b-a):
                continue
            rail = P[a:b+1]
            rev = Q[s:t-1:-1] if s>t else Q[s:t+1]
            C0 = rail + q[1:-1] + rev[::-1] + p[-2:0:-1]
            assert nx.is_simple_path(G, C0) and G.has_edge(C0[-1], C0[0])
            assert len(C0) == base
            C["actual simple connector cycles"] += 1


if __name__ == "__main__":
    cube_boundary()
    arithmetic()
    additive_cuts()
    physical()
    for k in sorted(C):
        print(k, C[k])
    print("All checks passed")
