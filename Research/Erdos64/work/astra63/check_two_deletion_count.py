"""Finite checks using NetworkX. Expanded skeletons test topology only."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from random import Random
import networkx as nx

stats=Counter()
rng=Random(582647)

def power(n):
    return n>=4 and (n & (n-1))==0

def add(G,n,a,b):
    u=list(range(max(G)+1,max(G)+n))
    G.add_edges_from(zip([a]+u,u+[b]))

def menu(G,x,z):
    return {len(path)-1 for path in nx.all_simple_paths(G,x,z)}

for k in range(2,7):
    for feet in combinations_with_replacement(range(4),k):
        if feet[0]!=0 or feet[-1]!=3:
            continue
        for it in range(16):
            p=[rng.choice((1,2,4,8,16)) for _ in feet]
            if any((p[i]==p[j]==1 and feet[i]==feet[j]) or
                   power(p[i]+p[j]+feet[j]-feet[i]) for i,j in combinations(range(k),2)):
                continue
            G=nx.path_graph(4)
            G.add_node(4)
            for a,b in zip(p,feet):
                add(G,a,4,b)
            assert nx.is_biconnected(G)
            stats["fans"]+=1
            stats["fans with repetitions"]+=len(set(feet))<k
            for it2 in range(4):
                x,z=rng.sample(sorted(G),2)
                assert 2*len(menu(G,x,z))+2>=k
                stats["fan terminal pairs"]+=1
            for h in range(4):
                for sig in (-1,1):
                    picks=[b+abs(a-h) for a,b in zip(feet,p) if sig*(a-h)>=0]
                    assert len(picks)==len(set(picks))
                    stats["directional lists"]+=1

for r in [nx.complete_graph(4),nx.wheel_graph(5),nx.complete_bipartite_graph(3,3)]:
    A=set(r)
    for run in range(6):
        G=r.copy()
        for a,b in sorted(r.edges()):
            if rng.randrange(2):
                G.remove_edge(a,b)
                add(G,rng.choice((2,3)),a,b)
                if rng.randrange(3)==0:
                    add(G,2,a,b)
        H={v:nx.induced_subgraph(G,set(G)-{v}).copy() for v in A}
        cap={v:min(max(menu(h,a,b)) for a,b in combinations(sorted(A-{v}),2))
             for v,h in H.items()}
        for y,h in H.items():
            assert any(A-{y}<=c for c in nx.biconnected_components(h))
            stats["deletions"]+=1
            for a,b in combinations(sorted(A-{y}),2):
                paths=list(nx.all_simple_paths(h,a,b))
                m=max(map(len,paths))-1
                for path in paths:
                    stats["anchor paths"]+=1
                    assert set(G[y]).intersection(path)<=A
                    for W in nx.connected_components(G.subgraph(set(G)-{y}-set(path))):
                        if not set(G[y]).intersection(W):
                            continue
                        feet=set(path).intersection(set().union(*(set(G[u]) for u in W)))
                        assert feet<=A
                        stats["foot tests"]+=1
                        if len(path)!=m+1 or len(feet)<2:
                            continue
                        for z in feet:
                            for arm in nx.all_simple_paths(G.subgraph(W|{z,y}),z,y):
                                if len(arm)<3 or not power(len(arm)-1):
                                    continue
                                x=min(feet-{z})
                                V=G.subgraph(W|{x})
                                ap=min((nx.shortest_path(V,x,v) for v in arm[1:-1]),key=len)
                                hit=arm.index(ap[-1])
                                back=ap+arm[:hit][::-1]
                                fwd=ap+arm[hit+1:]
                                assert nx.is_simple_path(h,back) and len(back)-1<=m
                                assert nx.is_simple_path(H[z],fwd) and len(fwd)-1<=4*cap[z]**2
                                assert len(arm)-1<=m+4*cap[z]**2
                                stats["exceptional splits"]+=1

for key,num in sorted(stats.items()):
    print(key,num)
assert stats["exceptional splits"]>0
