"""Finite rank and rooted descent tests for the two cap-free reductions."""
import networkx as nx
from collections import Counter
from itertools import combinations
import random

rng=random.Random(688)
C=Counter()


def rank(rows):
    pivots={}
    for v in rows:
        while v:
            t=v.bit_length()
            if t in pivots:v^=pivots[t]
            else:
                pivots[t]=v
                break
    return len(pivots)


def cycletest(G,sets):
    values={}
    for j,S in enumerate(sets):
        for a,b in S:
            e=frozenset({a,b})
            values[e]=values.get(e,0)^(1<<j)
    rows=[]
    for cyc in nx.cycle_basis(G):
        s=0
        for a,b in zip(cyc,cyc[1:]+cyc[:1]):
            s ^= values.get(frozenset({a,b}),0)
        rows.append(s)
    return rank(rows)


def trials(n):
    T=nx.wheel_graph(n)
    G=nx.Graph()
    labels=[("q",r) for r in range(rng.randint(1,4))]
    cuts=[]
    for i,(a,b) in enumerate(T.edges):
        if rng.randrange(2):
            group=[(i,j) for j in range(rng.randint(1,6))]
            nx.add_path(G,[a]+group+[b])
            if rng.randrange(2):
                G.add_edge(rng.choice(group),rng.choice(labels))
            cuts.append({(a,group[0])})
        else:G.add_edge(a,b)
    for i,q in enumerate(labels):
        for j in rng.sample(list(T),2):
            u=("u",i,j)
            nx.add_path(G,[j,u,q])
            cuts.append({(j,u)})
    assert nx.is_biconnected(G)
    chosen=rng.sample(cuts,rng.randrange(len(cuts)))
    assert cycletest(G,chosen)>=len(chosen)/3-len(labels)
    C["joint anchor-incidence ranks"]+=1
    for _ in range(4):
        F=nx.Graph([e for e in G.edges if rng.randrange(3)>0])
        S=[x for x in F if F.degree[x]<G.degree[x] and rng.randrange(4)]
        rows=[set(F.edges(x)) for x in S]
        assert cycletest(G,rows)>=len(S)/2-nx.number_connected_components(F)
        C["subset frontier ranks"]+=1


def descend(n):
    G=nx.cycle_graph(n)
    for a,b in combinations(G,2):
        if rng.random()<.11:G.add_edge(a,b)
    cyc=rng.choice(nx.cycle_basis(G))
    r=rng.choice(cyc)
    H=G.subgraph(set(G)-set(cyc))
    j=rng.randrange(len(cyc))
    e=frozenset((cyc[j-1],cyc[j]))
    marks={e}|{frozenset(a) for a in H.edges if rng.randrange(3)==0}
    def cost(path):
        return sum(frozenset({a,b}) in marks for a,b in zip(path,path[1:]))
    max0=max(cost(path) for v in G if v!=r for path in nx.all_simple_paths(G,r,v))
    for W in nx.connected_components(H):
        target=min(W)
        K=G.copy()
        K.remove_node(r)
        path=nx.shortest_path(K,next(v for v in cyc if v!=r),target)
        j=next(i for i,v in enumerate(path) if v in W)
        i=max(i for i,v in enumerate(path[:j]) if v in cyc)
        turn=path[i:j+1]
        micro=nx.cycle_graph(cyc)
        on=next(p for p in nx.all_simple_paths(micro,r,turn[0]) if cost(p))
        intro=on+turn[1:]
        assert nx.is_simple_path(G,intro)
        assert not W.intersection(intro[:-1])
        assert cost(intro)>0
        root=intro[-1]
        for v in W-{root}:
            for q in nx.all_simple_paths(G.subgraph(W),root,v):
                assert nx.is_simple_path(G,intro+q[1:])
                assert cost(q)<max0
                C["rooted path extensions"]+=1


if __name__=="__main__":
    for n in range(5,19):
        for _ in range(25):trials(n)
    for n in range(5,11):
        for _ in range(12):descend(n)
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
