"""Finite checks for the expanding starts and fixed outer layer."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import networkx as nx


C=Counter()


def check_annuli():
    for h in range(2,9):
        for L in (14,19,22):
            X=nx.grid_2d_graph(h,L+2)
            Y={(0,0),(h-1,0)}
            dist=nx.multi_source_dijkstra_path_length(X,Y,weight=None)
            outer={x for x in X if dist[x]==L}
            def flow(i):
                P=nx.DiGraph()
                for x in X:
                    if i<=dist[x]<=L:
                        P.add_edge((x,0),(x,1),capacity=1)
                        if dist[x]==i:P.add_edge('s',(x,0),capacity=10000)
                        if x in outer:P.add_edge((x,1),'t',capacity=10000)
                        for y in X[x]:
                            if i<=dist[y]<=L:P.add_edge((x,1),(y,0),capacity=10000)
                val,(A,B)=nx.minimum_cut(P,'s','t')
                cut={x for x in X if (x,0) in A and (x,1) in B}
                assert len(cut)==val
                f=nx.maximum_flow(P,'s','t')[1]
                W=nx.DiGraph((u,v) for u in f for v,c in f[u].items() if c)
                routes=[]
                for _ in range(val):
                    q=nx.shortest_path(W,'s','t')
                    W.remove_edges_from(zip(q,q[1:]))
                    routes.append([x[0] for x in q[1:-1:2]])
                assert sum(map(len,routes))==len(set().union(*map(set,routes)))
                return val,cut,routes
            prev=0
            for i in range(4):
                a,_,paths=flow(i)
                j=i+9
                b,D,_=flow(j)
                assert prev<=a<=b
                prev=a
                F0={x for x in X if dist[x]<=j} | D
                for W in nx.connected_components(nx.subgraph_view(X,filter_node=lambda x:x not in D)):
                    if W & (F0-D):
                        F0.update(W)
                graph=X.subgraph(F0)
                assert max(dist[x] for x in graph)<=L
                assert all(graph.degree(x)==X.degree(x) for x in graph if x not in D)
                # Every grid turn class is connected by the squares at its site.
                blocks=list(nx.biconnected_components(graph))
                for e in paths:
                    part=e[:1+next(u for u,x in enumerate(e) if dist[x]==j-4)]
                    assert len(part)>=6
                    assert any(set(part)<=K for K in blocks)
                    C["block prefixes"]+=1
                C["annular cuts"]+=1


def allocations():
    X=nx.grid_2d_graph(5,9)
    T=[(0,0),(0,1),(1,1),(4,1),(4,7),(0,8)]
    lists=[set(nx.single_source_shortest_path_length(X,t,cutoff=2)) for t in T]
    for k in range(1,10):
        def demand(S):
            return set().union(*(lists[i] for i in S))
        bad=[J for j in range(len(T)+1) for J in combinations(range(len(T)),j)
             if len(demand(J))<k*len(J)]
        J=bad[-1] if bad else ()
        L={(i,r) for i in range(len(T)) if i not in J for r in range(k)}
        G=nx.Graph()
        G.add_nodes_from(L)
        for a in L:
            for x in lists[a[0]]-demand(J):G.add_edge(a,('site',x))
        M=nx.bipartite.maximum_matching(G,top_nodes=L)
        assert L<=M.keys() and len({M[x] for x in L})==len(L)
        C['terminal assignments']+=len(L)


def exponents():
    for base in range(4,33):
        for e in range(8,301):
            # e represents a logarithm rounded upward.
            k=1
            while base**k<e:k+=1
            delta=F(1,base)
            p=1/(1-delta)
            assert 4**k<=4*e and delta**k*e<=1
            assert sum(delta**a for a in range(k))==p*(1-delta**k)
            assert sum((a+3)*delta**a for a in range(k))<5
            C['geometric exponents']+=1


if __name__=='__main__':
    if not __debug__:raise ValueError('run without -O')
    check_annuli()
    allocations()
    exponents()
    for key in sorted(C):print(key,C[key])
