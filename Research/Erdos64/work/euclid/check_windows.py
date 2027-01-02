"""Physical one-owner products and their independent price and shift bounds."""
from itertools import combinations
from collections import Counter
from random import Random

import networkx as nx

out = Counter()
rng = Random(649349)


def paths(g,x,y):
    return [[x]] if x==y else list(nx.all_simple_paths(g,x,y))


def price(g, p):
    return sum(g[u][v]['weight'] for u,v in zip(p,p[1:]))


def test(g,s,t):
    ps = paths(g,s,t)
    costs = {tuple(p):price(g,p) for p in ps}
    for a in sorted(set(costs.values()))[:-1]:
        F = set().union(*(p for p,l in costs.items() if l<=a))
        outside = {p:l for p,l in costs.items() if not set(p)<=F}
        if not outside:
            continue
        m = min(outside.values())
        delta = m-a-1
        J = {l for l in outside.values() if l<=m+delta}
        K = g.subgraph(F)
        union = set()
        counts = []
        for z in nx.connected_components(g.subgraph(set(g)-F)):
            for x,y in combinations(sorted(nx.node_boundary(g,z)),2):
                sub = g.subgraph(z|{x,y}).copy()
                if sub.has_edge(x,y):
                    sub.remove_edge(x,y)
                A = {price(g,p) for p in paths(sub,x,y)}
                S = set()
                for i,j in ((s,t),(t,s)):
                    for p in paths(K,x,i):
                        for q in paths(K,y,j):
                            if set(p).isdisjoint(q):
                                S.add(price(g,p)+price(g,q))
                assert A and S and min(S)<=a
                prod = {i+j for i in A for j in S}
                assert prod<=set(outside.values())
                choices = {l for l in prod if l <= m+delta}
                if not choices:
                    continue
                d = m+delta-min(prod)
                A0 = {i for i in A if i<=min(A)+d}
                S0 = {j for j in S if j<=min(S)+d}
                assert {min(A)+j for j in S0} <= J
                assert {i+min(S) for i in A0} <= J
                W = max(0,delta-1)
                covered = {i+j for i in S0 for j in range(W+1)}
                assert max(covered)-min(covered)+1==len(covered)
                counts.append(len(A0)*len(S0))
                union.update(choices)
                out["multiple_shifts"] += len(S0)>1
                out["multiple_open"] += len(A0)>1
                out["pairs"] += 1
        assert union==J and max(counts)*len(counts)>=len(J)
        out["windows"] += 1
        out["old_guard_fails"] += m+delta>=2*(m-a)


for i in range(350):
    n=rng.randrange(5,9)
    g=nx.gnp_random_graph(n,rng.uniform(.24,.47),seed=rng)
    for e in g.edges:
        g.edges[e]['weight'] = rng.randint(1,13)
    test(g,0,1)
assert out["multiple_shifts"]>0 and out["old_guard_fails"]>0
print(dict(sorted(out.items())))
