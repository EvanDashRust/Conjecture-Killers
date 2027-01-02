"""Test site ownership and passage separation, without numerical comparison."""
from collections import Counter
from itertools import combinations
import networkx as nx


def pieces(X, S, counts):
    for left,right in combinations(X,2):
        poles={left,right}
        H=X.subgraph(set(X)-poles)
        parts=[p for p in nx.connected_components(H) if not p&S]
        for k in (1,2):
            for pp in combinations(parts,k):
                inner=set().union(*pp)
                assert not inner&S
                Y=X.subgraph(inner|poles).copy()
                for variant in [True,False] if Y.has_edge(left,right) else [True]:
                    if not variant:
                        Y.remove_edge(left,right)
                    if Y.degree(left)!=2 or Y.degree(right)!=2:
                        continue
                    if any(Y.degree(i)<3 for i in inner) or not nx.is_biconnected(Y):
                        continue
                    assert all(set(Y[i])==set(X[i]) for i in inner)
                    assert nx.node_boundary(X,inner)==poles
                    counts["eligible"]+=1
                    yield inner,poles


def cuts(X,S,counts):
    Y=X.subgraph(set(X)-S)
    for comp in nx.connected_components(Y):
        for D in nx.biconnected_components(Y.subgraph(comp)):
            if len(D)<3:
                continue
            at={v:{v} for v in D}
            for p in nx.connected_components(Y.subgraph(comp-D)):
                site,=nx.node_boundary(Y,p)
                at[site]|=p
            red={v for v in D if nx.node_boundary(X,at[v])&S}
            for a,b in combinations(D,2):
                for part in nx.connected_components(Y.subgraph(D-{a,b})):
                    if part & red:
                        counts["reaching cut"]+=1
                        continue
                    allsites=set().union(*(at[t] for t in part))
                    # In particular, a light branch leading to a cut name
                    # cannot be charged in this interior.
                    assert nx.node_boundary(X,allsites)<={a,b}
                    assert all(not (set(X[t]) & S) for t in allsites)
                    counts["clean sides"]+=1


def double(counts):
    # Synthetic bivalent-port bodies. K4-e is for geometry, not avoidance.
    for gap in range(5):
        X=nx.Graph()
        for first in (0,3+gap):
            X.add_edges_from((first+u,first+v) for u,v in combinations(range(4),2)
                             if (u,v)!=(0,3))
        nx.add_path(X,list(range(3,4+gap)))
        A,B=set(range(4)),set(range(3+gap,7+gap))
        C=nx.shortest_path(X,3,3+gap)
        for i in A-{3}:
            for j in B-{3+gap}:
                for p in nx.all_simple_paths(X.subgraph(A),i,3):
                    for r in nx.all_simple_paths(X.subgraph(B),3+gap,j):
                        path=p[:-1]+C+r[1:]
                        assert nx.is_simple_path(X,path)
                        assert len(path)-1==len(p)+len(r)-2+gap
                        counts["joined arms"]+=1


if __name__=="__main__":
    cnt=Counter()
    for X in nx.graph_atlas_g():
        if not 4<=len(X)<=6 or not nx.is_connected(X):
            continue
        for k in range(1,4):
            for labels in combinations(X,k):
                S=set(labels)
                cuts(X,S,cnt)
                E=list(pieces(X,S,cnt))
                if k==3:
                    H=X.copy()
                    H.add_edges_from(combinations(S,2))
                    if nx.node_connectivity(H)>=3:
                        assert not E
                        cnt["completed hosts"]+=1
    double(cnt)
    print(sorted(cnt.items()))
