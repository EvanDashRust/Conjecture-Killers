"""Check the linear cross-list charge and actual fold failures."""
from collections import Counter
from random import Random
from itertools import combinations
import networkx as nx

rng=Random(650975)
out=Counter()


def disjoint(g,paths,c):
    sections=[]
    charges=0
    bad=set()
    for i,p in enumerate(paths):
        assert nx.is_simple_path(g,p)
        assert all(set(p).isdisjoint(r) for r in paths[:i])
        loc={x:j for j,x in enumerate(p)}
        taken=[]
        start=0
        while start<len(p):
            end=min(start+rng.randrange(4),len(p)-1)
            a=set(p[start:end+1])
            for j in range(2):
                a|={v for v in sorted(nx.node_boundary(g,a)) if v not in loc and
                    not any(v in t for t in taken) and rng.random()<.5}
            assert nx.is_connected(g.subgraph(a))
            assert all(a.isdisjoint(t) for t in taken)
            sections.append((i,a))
            taken.append(a)
            start=end+c+1
        for part in nx.connected_components(g.subgraph(set(g)-set(p))):
            if not any(r[0] in part for j,r in enumerate(paths) if i!=j):
                continue
            hits=[loc[v] for v in nx.node_boundary(g,part) if v in loc]
            if hits:
                assert max(hits)-min(hits)<=c
            which=[a for a in taken if not a.isdisjoint(part)]
            assert len(which)<=1
            if which:
                bad.add(id(which[0]))
            charges+=1
    assert len(bad)<=charges<=2*(len(paths)-1)
    selected=[(i,a) for i,a in sections if id(a) not in bad]
    for i,a in selected:
        assert all(a.isdisjoint(q) for j,q in enumerate(paths) if j!=i)
    for (_,a),(_,b) in combinations(selected,2):
        assert a.isdisjoint(b)
    out["paths"]+=len(paths)
    out["demand_sets"]+=1
    out["charges"]+=charges
    out["survivors"]+=len(selected)
    out["removed"]+=len(bad)


for n in range(3,57):
    for repeat in range(5):
        g=nx.random_labeled_tree(n,seed=rng)
        for _ in range(3):
            g.add_edge(*rng.sample(range(n),2))
        c=max([3]+[len(cycle) for cycle in nx.simple_cycles(g)])
        remaining=set(g)
        paths=[]
        while remaining:
            p=[rng.choice(sorted(remaining))]
            remaining.remove(p[0])
            for i in range(8):
                nxt=set(g[p[-1]]) & remaining
                if not nxt:
                    break
                p.append(rng.choice(sorted(nxt)))
                remaining.remove(p[-1])
            paths.append(p)
        disjoint(g,paths,c)
for count in (3,6,12,25):
    g=nx.Graph()
    rails=[]
    for i in range(count):
        p=[(i,j) for j in range(90)]
        nx.add_path(g,p)
        rails.append(p)
        if i:
            g.add_edge((i,20),(i-1,60))
        for j in range(5,90,7):
            nx.add_path(g,[(i,j),(i,j,99),(i,j-1)])
    disjoint(g,rails,3)


def power(n):
    return n>=4 and n&(n-1)==0


# Exhaust actual identifications at all choices of deleted sets in small
# connected dyadic-free graphs. Inspect every new folded dyadic cycle.
for g in nx.graph_atlas_g():
    if not 4<=len(g)<=7 or not nx.is_connected(g):
        continue
    if any(power(len(p)) for p in nx.simple_cycles(g)):
        continue
    for h in (2,3):
        for Y in combinations(g,h):
            projected={}
            for component in nx.connected_components(g.subgraph(set(g)-set(Y))):
                F=nx.Graph(g.subgraph(component))
                contacts={i:set(g[i]) & set(Y) for i in F}
                candidates=[(2,*sorted(e)[:2]) for e in contacts.values() if len(e)>=2]
                F.add_node(-1)
                F.add_edges_from((i,-1) for i,e in contacts.items() if e)
                for cycle in nx.simple_cycles(F):
                    if not power(len(cycle)):
                        continue
                    assert -1 in cycle
                    j=cycle.index(-1)
                    x=cycle[j-1]
                    y=cycle[(j+1)%len(cycle)]
                    for a in contacts[x]:
                        for b in contacts[y]:
                            assert a!=b
                            candidates.append((len(cycle),a,b))
                            out["unfolded"]+=1
                if candidates:
                    price,a,b=rng.choice(candidates)
                    out["failed_folds"]+=1
                    proj=projected.setdefault(price,nx.Graph())
                    assert not proj.has_edge(a,b)
                    proj.add_edge(a,b)
            for pr in projected.values():
                assert not any(power(len(p)) for p in nx.simple_cycles(pr))
            out["deletion_sets"]+=1
# A full-price triangle on any two different feet at each selected
# label. Include coinciding feet between different labels.
for n in range(3,9):
    for _ in range(10):
        g=nx.random_labeled_tree(n,seed=rng)
        for _ in range(2):
            g.add_edge(*rng.sample(range(n),2))
        A=rng.sample(range(n),3)
        B=rng.sample(range(n),3)
        costs={}
        for i,j in combinations(range(n),2):
            costs[i,j]=costs[j,i]={len(p)-1 for p in nx.all_simple_paths(g,i,j)}
        for v in g:
            costs[v,v]={0}
        W=max(max(costs[u,v]) for C in (A,B) for u,v in combinations(C,2))
        scores=[costs[u,v] for u in A for v in B]
        d=min(map(min,scores))
        p=max(map(max,scores))
        for values in scores:
            assert min(values)<=d+2*W and max(values)>=p-2*W
            out["foot_tests"]+=1
print(dict(sorted(out.items())))
