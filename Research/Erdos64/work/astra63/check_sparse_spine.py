"""Weighted consequences of a cycle cover. Synthetic positive prices."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from random import Random
import networkx as nx

rng=Random(586817)
stats=Counter()
ratio=Fraction(0)
for g in nx.graph_atlas_g():
    if len(g)<4 or min(dict(g.degree()).values())<3 or nx.node_connectivity(g)<3:
        continue
    def edge(a,b):
        return tuple(sorted((a,b)))
    def links(p):
        return {edge(x,y) for x,y in zip(p,p[1:])}
    def cost(e):
        return sum(w[uv] for uv in e)
    cycles=[links(c+c[:1]) for c in nx.simple_cycles(g)]
    paths=[links(p) for x,y in combinations(sorted(g),2) for p in nx.all_simple_paths(g,x,y)]
    reps=[(e[0],e[1]) for e in sorted(g.edges())]
    w={e:rng.randint(1,57) for e in reps}
    w[rng.choice(reps)]=1024
    L=max(map(cost,cycles))
    assert all(2*cost(p)<=5*L for p in paths)
    stats["all-edge path comparisons"]+=len(paths)
    for e in rng.sample(reps,3):
        h=g.copy()
        h.remove_edge(*e)
        assert nx.is_biconnected(h)
        V=max(cost(links(p)) for p in nx.all_simple_paths(h,*e))
        assert all(cost(c)<=2*V for c in cycles if e not in c)
        assert all(cost(c)-w[e]<=V for c in cycles if e in c)
        v=max(cost(p-{e}) for p in paths)
        assert v<=5*V
        ratio=max(ratio,Fraction(v,V))
        stats["zeroed-edge comparisons"]+=len(paths)
        stats["zeroed exposures"]+=1
    stats["skeletons"]+=1

print("Largest observed off-edge path to return ratio",ratio)
for label,count in sorted(stats.items()):
    print(label,count)
