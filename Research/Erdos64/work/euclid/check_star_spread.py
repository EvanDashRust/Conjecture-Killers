"""The all-continuation and signed arithmetic used in StarSpread."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from itertools import combinations
import networkx as nx

out = Counter()
rng = Random(97364)


def prices(g, a, b):
    return {len(p)-1 for p in nx.all_simple_paths(g, a,b)}


def width(S):
    return max(S)-min(S)


for n in range(3,9):
    for repeat in range(18):
        labels = set(range(n,n+2+repeat%3))
        k = nx.random_labeled_tree(n,seed=rng)
        for u,v in combinations(range(n),2):
            if not k.has_edge(u,v) and rng.randrange(12)==0:
                k.add_edge(u,v)
        for z in sorted(labels):
            for j in range(1+rng.randrange(2)):
                k.add_edge(z,rng.randrange(n))
        allowed=set(k)-labels
        used=set(labels)
        P=0
        for u,v in combinations(sorted(labels),2):
            for path in nx.all_simple_paths(k.subgraph(allowed|{u,v}),u,v):
                used.update(path)
                P=max(P,len(path)-1)
        k=k.subgraph(used).copy()
        ordinary=set(k)-labels
        assert nx.is_connected(k.subgraph(ordinary))
        h=k.copy()
        x=-1
        arms=[]
        fresh=n+10
        for v in rng.sample(sorted(ordinary),min(len(ordinary),5)):
            mid=list(range(fresh,fresh+2+rng.randrange(3)))
            fresh+=len(mid)
            piece=nx.path_graph([x,*mid,v])
            if rng.randrange(2):
                nx.add_path(piece,[mid[0],fresh,mid[1]])
                fresh+=1
            h=nx.compose(h,piece)
            arms.append((v,prices(piece,x,v)))
        T=min(min(q) for v,q in arms)
        for z in sorted(labels):
            true=prices(h.subgraph(set(h)-(labels-{z})),x,z)
            assert min(true)<=T+P
            union=set()
            for v,body in arms:
                tails=prices(k.subgraph(ordinary|{z}),v,z)
                assert min(tails)<=P
                assert width(body)+width(tails)<=width(true)
                union.update(p+q for p in body for q in tails)
                out["arm_contacts"]+=1
            assert true==union
            out["hub_pairs"]+=1
        out["cores"]+=1

# Exact signed threshold, including c=1/3, and its limiting obstruction.
for i in range(1,201):
    gamma=F(i,200)
    top=(1+gamma)/(3+gamma)
    assert top>F(1,3)
    for j in (0,1,3,9,49,99,999):
        c=top-(top-F(1,3))/(j+1)
        sub=(gamma+2*c/(1-c)-1)/2
        assert 0<sub<gamma
        assert (1+sub)*(1-c)/2>c
        assert (1+gamma)*(1-top)/2==top
        out["thresholds"]+=1
print(dict(sorted(out.items())))
