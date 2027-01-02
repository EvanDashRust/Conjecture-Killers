"""All thresholds on actual cycle bases, and ordinary locks in test networks."""
from collections import Counter
from random import Random
from itertools import combinations
import networkx as nx
from probe_exchange import probe
from itertools import permutations

rng = Random(649346)
out = Counter()


def key(x, y):
    return tuple(sorted((x, y)))


def check(g, x, y):
    paths = list(nx.all_simple_paths(g, x, y))
    d = min(map(len,paths))-1
    vage = {}
    eage = {}
    for p in sorted(paths,key=len):
        for z in p:
            vage.setdefault(z, len(p)-1)
        for i,j in zip(p,p[1:]):
            eage.setdefault(key(i,j), len(p)-1)
    assert len(eage) == g.size()
    for p in paths:
        a = [vage[x]]
        for u,v in zip(p,p[1:]):
            a.extend([eage[key(u,v)],vage[v]])
        assert sum(abs(i-j) for i,j in zip(a,a[1:])) <= 2*(len(p)-1-d)
        out["alternating"] += 1
    h = g.copy()
    nx.add_path(h, [x,len(g),len(g)+1,y])
    for u,v in h.edges:
        eage.setdefault(key(u,v),d)
    for c in nx.simple_cycles(h):
        w = [eage[key(u,v)] for u,v in zip(c,c[1:]+c[:1])]
        jump = sum(max(0,b-a) for a,b in zip(w,w[1:]+w[:1]))
        assert jump <= len(c)-2
        out["cycles"] += 1
        out["tight"] += jump == len(c)-2
    gaps = []
    for i in h:
        costs = sorted(eage[key(i,j)] for j in h[i])
        gaps.extend(b-a for a,b in zip(costs,costs[1:]) if a<b)
        if i in vage and i not in (x,y):
            assert costs[:2] == [vage[i]]*2
    basis = nx.cycle_basis(h, root=x)
    for t in range(len(h)):
        for a in (1,2,5):
            assert sum(w**a for w in gaps if w>t) <= 2*sum(
                (len(c)-2)**a for c in basis if len(c)-2>t)
            out["threshold_moments"] += 1
    for a in sorted(set(vage.values()))[:-1]:
        F = {i for i in g if vage[i] <= a}
        for z in nx.connected_components(g.subgraph(set(g)-F)):
            m = min(vage[i] for i in z)
            for u in sorted(nx.node_boundary(g,z)):
                if u in (x,y) or g.degree(u)<3 or len(set(g[u])-z)!=2:
                    continue
                costs = sorted(eage[key(u,j)] for j in h[u])
                assert costs[2]>=m and costs[2]-vage[u] in gaps
                out["locks"] += 1
    out["networks"] += 1


for g in nx.graph_atlas_g():
    if not 3<=len(g)<=7 or g.size()>11 or not nx.is_biconnected(g):
        continue
    x,y = rng.sample(sorted(g),2)
    check(g,x,y)
for n in range(2,6):
    for perm in permutations(range(1,n)):
        for i,j in combinations(range(n),2):
            assert probe([0]+list(perm)+[n],i,j) is None
            out["linear_exchanges"] += 1
print(dict(sorted(out.items())))
