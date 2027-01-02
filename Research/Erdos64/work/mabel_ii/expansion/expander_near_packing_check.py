"""Weighted initial and terminal payments for expander_near_packing.md."""
from itertools import combinations
from random import Random
import networkx as nx


def payments(G,rng):
    values={frozenset((a,b)):rng.randint(1,10) for a,b in G.edges}
    def strength(Q):
        return sum(values[frozenset((a,b))] for a,b in zip(Q,Q[1:]))
    Ps = [p for a,b in combinations(G,2) for p in nx.all_simple_paths(G,a,b)]
    L = max(map(strength,Ps))
    count=attempts=0
    for P in rng.sample(Ps,min(5,len(Ps))):
        w=strength(P)
        outsiders=[Q for Q in Ps if set(Q).isdisjoint(P)]
        for Q in rng.sample(outsiders,min(5,len(outsiders))):
            t=min(w,strength(Q))
            marks={v for i,v in enumerate(P)
                   if 2*w-2*L+t<=2*strength(P[:i+1])<=2*L-t}
            assert len(marks)<=2*(L-t)+1
            R=G.subgraph(set(G)-marks)
            assert set(nx.node_connected_component(R,Q[0])).isdisjoint(P)
            count+=1
            for i,u in enumerate(P):
                for j,v in enumerate(Q):
                    W=G.subgraph((set(G)-set(P)-set(Q))|{u,v})
                    if not nx.has_path(W,u,v):
                        continue
                    assert u in marks
                    a=max(strength(P[:i+1]),strength(P[i:]))
                    b=max(strength(Q[:j+1]),strength(Q[j:]))
                    for route in nx.all_simple_paths(W,u,v):
                        assert a+strength(route)+b<=L
                        assert strength(route)<=L-t
                        attempts+=1
    return count,attempts


def rounds():
    total=steps=0
    for G in nx.graph_atlas_g():
        if not 4<=len(G)<=6 or not nx.is_connected(G):
            continue
        B=nx.number_connected_components
        C=max(1,max(B(G.subgraph(set(G)-set(S)))/len(S)
                    for i in range(1,len(G)) for S in combinations(G,i)))
        X={0}
        while len(X)<len(G):
            D=list(nx.connected_components(G.subgraph(set(G)-X)))
            more=X|{min(U) for U in D}
            assert len(more)<=(1+C)*len(X)+1e-9
            X=more
            steps+=1
        total+=1
    return total,steps


def supports():
    # One small surviving light piece, in the graph before any torso projection.
    tested=0
    for T in nx.graph_atlas_g():
        if len(T) not in (5,6) or min(dict(T.degree()).values())<3:
            continue
        if nx.node_connectivity(T)<3:
            continue
        for a,b in combinations(T,2):
            V=set(T)-{a,b}
            for v in V:
                W=V-{v}
                if sum(u in W for x in (a,b) for u in T[x])!=2:continue
                if not nx.is_connected(T.subgraph(W)):continue
                D={v}|{u for x in (a,b) for u in T[x] if u in W}
                assert len(D)<=3
                for i in range(1,len(V-D)+1):
                    for U in combinations(V-D,i):
                        assert len({y for u in U for y in T[u] if y in V and y not in U})>=3
                tested+=1
    return tested

if __name__=="__main__":
    rng=Random(20270103)
    result = [payments(T,rng) for T in nx.graph_atlas_g()
              if 4<=len(T)<=6 and nx.is_connected(T)]
    print("weighted pairs, connectors",*map(sum,zip(*result)))
    print("graph sets, simultaneous cut rounds",*rounds())
    print("three-loss light sides",supports())
