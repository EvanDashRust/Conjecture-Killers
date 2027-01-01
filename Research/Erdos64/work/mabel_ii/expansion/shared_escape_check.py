"""Finite arithmetic and support tests for the weighted expansion lemma.

Theta is enlarged to 1/2 in the split fixtures so that small exposed inputs
are possible. The split proof needs only theta*(1+mu) <= 1 and beta <= 1/4.
No fixture is claimed to be a counterexample.
"""
from collections import Counter
from functools import lru_cache
from math import log
from random import Random

import networkx as nx

R = Random(755)
STAT = Counter()


def run(g):
    n = len(g)
    sets = [frozenset(i for i in g if (m >> i) & 1) for m in range(1, 1 << n)]
    connected = [s for s in sets if nx.is_connected(g.subgraph(s))]
    supports = [s for s in connected if len(s) >= 2 and R.random() < .55]
    supports += [s for s in connected if len(s)==1 and R.random() < .35]
    @lru_cache(None)
    def weight(V):
        return max([0]+[1+weight(V-s) for s in supports if s <= V])
    beta = .25
    theta = .5
    mu = .25
    def f(n):
        return 1/(1+log(n))
    def F(V):
        m = len(V)
        return m**(-beta)*max(0,weight(V)-mu*m+mu*m*f(m)/2)
    def ext(V):
        return set().union(*(g[x] for x in V))-V
    def b(V):
        return sum(g.degree(x)<3 or bool(set(g[x])-V) for x in V)
    for V in sets:
        m = len(V)
        if m < 2:
            continue
        valid = F(V)>0 and b(V)<=theta*F(V) and not any(
            F(A)>0 and b(A)<=theta*F(A) for A in sets if A<V)
        if valid:
            STAT["minimal weighted regions"] += 1
        for A in sets:
            s = len(A)
            if not A < V or 2*s > m:
                continue
            Y = ext(A) & V
            y = len(Y)
            if valid:
                alpha = beta*theta*F(V)/(6*m) + theta*mu*log(2)/(6*m**beta*(1+log(m))**2)
                assert y/s + 1e-10 >= alpha
                STAT["expansion at a minimum"] += 1
            if 2*y >= s:
                continue
            W1,W2 = A|Y,V-A
            assert weight(W1)+weight(W2) >= weight(V)-y
            assert b(W1)+b(W2) <= b(V)+2*y
            if F(V)>0:
                bound = (m-s/2)**(-beta)*(m**beta*F(V)
                    +mu*s*(f(s)-f(m))/2-(1+mu)*y)
                assert F(W1)+F(W2)+1e-10 >= bound
            STAT["weighted split"] += 1
            STAT["strict packing loss"] += weight(W1)+weight(W2) < weight(V)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for g in nx.graph_atlas_g():
        if len(g) >= 3:
            run(g)
    for k,v in sorted(STAT.items()):
        print(k, v)
    print("Connected-support packing and weighted split inequality passed")
