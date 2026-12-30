"""Finite geometric tests for absolute_deletion_count. No extremal constants used."""
import networkx as nx
from itertools import combinations
from random import Random
from collections import Counter

rng=Random(5859)
stats=Counter()

def e(x,y):
    return tuple(sorted((x,y)))

def steps(p):
    return [e(x,y) for x,y in zip(p,p[1:])]

def weights(p,w):
    return sum(w[uv] for uv in steps(p))

for g in nx.graph_atlas_g():
    if len(g)<4 or min(dict(g.degree()).values())<3 or nx.node_connectivity(g)<3:
        continue
    marker=e(*rng.choice(sorted(g.edges())))
    a,b=marker
    w={e(x,y):rng.randint(1,40) for x,y in g.edges()}
    one=rng.choice([f for f in w if f!=marker])
    w[one]=2000
    base=g.copy()
    base.remove_edge(*marker)
    costs={}
    for v in sorted(g):
        h=g.copy()
        h.remove_node(v)
        upper=[]
        for s,t in combinations(sorted(h),2):
            paths=list(nx.all_simple_paths(h,s,t))
            upper.append(max(weights(path,w) for path in paths))
            stats['full pairs']+=1
            for p in paths:
                if marker in steps(p):
                    i=steps(p).index(marker)
                    assert len(steps(p[:i+1]))+len(steps(p[i+1:]))+1==len(p)-1
                    stats['split at exterior']+=1
        restored=min(upper)
        if v not in marker:
            h.remove_edge(*marker)
            assert nx.is_connected(h)
            chain=list(nx.all_simple_paths(h,a,b))
            assert set().union(*(set(steps(p)) for p in chain))=={e(x,y) for x,y in h.edges()}
            internal=max(weights(p,w) for p in chain)
            for c in nx.simple_cycles(h):
                assert weights(c+c[:1],w)<=2*internal
                stats['unrestored cycles']+=1
        else:
            internal=restored
        costs[v]=(internal,restored)

    cycles=[(set(steps(p+p[:1])),weights(p+p[:1],w)) for p in nx.simple_cycles(base)]
    for y,z in combinations(sorted(g),2):
        left=base.copy()
        if left.has_edge(y,z):
            left.remove_edge(y,z)
        assert nx.is_connected(left)
        for edges,l in cycles:
            if e(y,z) in edges:
                continue
            for i in (0,1):
                for j in (0,1):
                    assert l<=4*max(costs[y][i],costs[z][j])
                    stats['shared slot omitted']+=1
            if all(any(v in link for link in edges) for v in (y,z)):
                stats['two separated sites on a cycle']+=1
    stats['skeletons']+=1

for i in range(5000):
    p=rng.randint(1,128)
    d=rng.randint(1,(p+1)//2)
    A={d,p} | {rng.randint(d,p) for _ in range(rng.randint(0,10))}
    g=max((y-x for x,y in zip(sorted(A),sorted(A)[1:])),default=0)
    l=rng.randint(2,51)
    r=2*l+g+rng.randint(3,10)
    S={a+t for a in A for t in range(l,r+1)}
    assert len(S)==r+p-l-d+1
    assert any(x>=4 and x & (x-1)==0 for x in S)
    stats['gap absorptions']+=1
for label,n in sorted(stats.items()):
    print(label,n)
