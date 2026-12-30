"""Topology and synthetic menu controls using NetworkX."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx

stats = Counter()
rng = Random(585638)

def edge(x,y):
    return tuple(sorted((x,y)))

def edges(p):
    return {edge(x,y) for x,y in zip(p,p[1:])}

def check_paths(g,s,t,A):
    seen={}
    prices=set()
    for p in nx.all_simple_paths(g,s,t):
        e=edges(p)
        base=sum(A[a][0] for a in e)
        choices={base}
        for a in e:
            seen.setdefault(a,base-A[a][0])
            choices={u+v-A[a][0] for u in choices for v in A[a]}
        prices.update(choices)
        stats['simple routes']+=1
    assert set(seen)=={edge(x,y) for x,y in g.edges()}
    for e,v in seen.items():
        assert all(v+d in prices for d in A[e])
        stats['translations']+=1
    stats['pairs']+=1

def geometry(g):
    cycles=[edges(p+[p[0]]) for p in nx.simple_cycles(g)]
    for trial in range(3):
        a,b=rng.choice(sorted(g.edges()))
        marker=edge(a,b)
        A={}
        for u,v in g.edges():
            k=rng.randint(1,6)
            A[edge(u,v)]=(k,k+1,k+rng.randint(2,17))
        A[marker]=(rng.randint(2,10),)
        if trial==1:
            heavy=rng.choice([e for e in A if e!=marker])
            A[heavy]=(1,2,4096)
        if trial==2:
            i=rng.choice(list(g))
            for j in rng.sample([j for j in g[i] if edge(i,j)!=marker],2):
                A[edge(i,j)]=(1,2,4096)
        costs=[sum(A[e][-1] for e in c) for c in cycles]
        longest={}
        for y in g:
            longest[y]=max(p for p,c in zip(costs,cycles) if all(y not in e for e in c))
            if trial:
                continue
            h=g.copy()
            h.remove_node(y)
            assert nx.is_biconnected(h)
            x,z=rng.sample(sorted(h),2)
            check_paths(h,x,z,A)
            if y not in marker:
                h.remove_edge(a,b)
                assert nx.is_connected(h)
                check_paths(h,a,b,A)
                stats['marker-free pairs']+=1
        for p,c in zip(costs,cycles):
            if marker in c:
                continue
            small=[v for v in g if 3*longest[v]<p]
            assert len(small)<=2 and set(small)<=set().union(*map(set,c))
            if len(small)==2:
                assert tuple(sorted(small)) in c
            stats['short sites '+str(len(small))]+=1
        stats['weighted openings']+=1

def interior_test(g):
    marker=edge(*rng.choice(list(g.edges())))
    for y in g:
        h=g.copy()
        h.remove_node(y)
        inside={}
        for u,v in list(h.edges()):
            e=edge(u,v)
            i,j=max(h)+1,max(h)+2
            h.remove_edge(u,v)
            h.add_edges_from([(u,i),(i,j),(j,v)])
            inside[e]={i,j}
        assert nx.is_biconnected(h)
        physical=set(h)-inside.get(marker,set())
        for u,v in combinations(sorted(physical),2):
            eligible={e for e,I in inside.items() if not I.intersection((u,v))}
            seen=set()
            for p in nx.all_simple_paths(h,u,v):
                route=edges(p)
                for e in eligible:
                    if set(p).intersection(inside[e]):
                        i,j=sorted(inside[e])
                        assert edge(i,j) in route and set(e)<=set(p)
                        seen.add(e)
                if seen==eligible:
                    break
            assert seen==eligible
            stats['subdivided endpoints']+=1

graphs=[g for g in nx.graph_atlas_g() if len(g)>=4 and
        min(dict(g.degree()).values())>=3 and nx.node_connectivity(g)>=3]
for g in graphs:
    geometry(g)
for g in [g for g in graphs if len(g)<=5]+[nx.wheel_graph(6),nx.complete_bipartite_graph(3,3)]:
    interior_test(g)
print("Three-connected atlas skeletons",len(graphs))
for k,v in sorted(stats.items()):
    print(k,v)
