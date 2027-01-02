"""Finite controls for radial_label_rank.md."""
from collections import Counter, defaultdict
from itertools import combinations
import networkx as nx

C=Counter()


def edges(P):
    return {tuple(sorted(e)) for e in zip(P,P[1:])}


def spans(rows):
    states={frozenset():frozenset()}
    for code,cycle in rows:
        for a,b in list(states.items()):
            states.setdefault(a^code,b^cycle)
    return states


def projections(G,W):
    T=set(G)-set(W)
    L=set(nx.node_boundary(G,W))
    X=G.subgraph(T)
    if len(L)<2:
        return
    F=G.subgraph(W|L).copy()
    F.remove_edges_from(list(G.subgraph(L).edges()))
    for x,y in combinations(sorted(L),2):
        if not nx.has_path(X,x,y):
            continue
        inside=G.subgraph(W|{x,y}).copy()
        if inside.has_edge(x,y):
            inside.remove_edge(x,y)
        dist=nx.single_source_shortest_path_length(inside,x)
        d=dist[y]
        a={v:min(u,d) for v,u in dist.items()}
        index={}
        for u in L:
            for v in F[u]:
                index[tuple(sorted((u,v)))]=(u,0 if u in (x,y) else a[v])
        edgeset=frozenset(index)
        cyc=[frozenset(edges(path+path[:1])) for path in nx.cycle_basis(G)]
        def code(Z):
            out=set()
            for e in Z & edgeset:
                out.symmetric_difference_update([index[e]])
            return frozenset(out)
        labels=spans((code(c),c) for c in cyc)
        expect=len(set(index.values()))-nx.number_connected_components(X)
        assert len(labels)==1<<expect
        goal=frozenset([(x,0),(y,0)])
        assert goal in labels
        for Z in spans((c,c) for c in cyc):
            if code(Z)!=goal:
                continue
            Y=nx.Graph()
            def spec(u,v):
                return index[tuple(sorted((u,v)))] if u in L else u
            for u,v in Z:
                if u in W or v in W:
                    Y.add_edge(spec(u,v),spec(v,u))
            assert nx.shortest_path_length(Y,(x,0),(y,0))>=d
            C["split witnesses"]+=1
        C["rank tests"]+=1
        C["outside disconnected"]+=nx.number_connected_components(X)>1
        C["proper metric strictly longer"]+=nx.shortest_path_length(F,x,y)<d


def negative(r):
    G=nx.path_graph(3*r+2)
    W=set(G)
    u,x=3*r+2,3*r+3
    y=x+5
    nx.add_path(G,[0,u,3*r+1])
    nx.add_path(G,[0,*range(x,y+1),3*r+1])
    assert sorted(len(c) for c in nx.simple_cycles(G))==sorted([3*r+3,3*r+8,9])
    projections(G,W)


if __name__=="__main__":
    for G in nx.graph_atlas_g():
        if 4<=len(G)<=7 and G.size()<=10 and nx.is_biconnected(G):
            for size in range(1,min(5,len(G)-1)):
                for U in combinations(G,size):
                    W=set(U)
                    if nx.is_connected(G.subgraph(W)):
                        projections(G,W)
    for r in range(1,20,2):
        negative(r)
    for key in sorted(C):
        print(key,C[key])
    print("All checks passed")
