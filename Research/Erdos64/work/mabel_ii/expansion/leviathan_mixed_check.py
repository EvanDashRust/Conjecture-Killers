"""Finite checks on block centers, true projections and all proper prices."""
import networkx as nx
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random


rng=Random(640860)
C=Counter()


def prices(Z,L):
    labels=sorted(L)
    costs={}
    for x,y in combinations(labels,2):
        T=Z.copy()
        T.add_edges_from((x,w) for w in L[x])
        T.add_edges_from((y,w) for w in L[y])
        P={len(p)-1 for p in nx.all_simple_paths(T,x,y)}
        assert len(P)
        costs[x,y]=costs[y,x]=(min(P),max(P))
    return costs


def verify(Z,L,colors):
    P=prices(Z,L)
    a=max([0]+[p for (i,j),(d,p) in P.items() if colors[i]==colors[j]])
    b=min(d for (i,j),(d,p) in P.items() if colors[i]!=colors[j])
    if a>=b:
        return
    R=max(F(p,d) for (i,j),(d,p) in P.items() if colors[i]!=colors[j])
    C["label systems"]+=1
    if a:
        C["systems with shared classes"]+=1
    B=nx.Graph()
    B.add_nodes_from(Z)
    for i,part in enumerate(nx.biconnected_components(Z)):
        for v in sorted(part):
            B.add_edge(v,("B",i))
    assert nx.is_tree(B)
    for root in list(B):
        T=nx.bfs_tree(B,root)
        depths=nx.single_source_shortest_path_length(B,root)
        sub={w:(nx.descendants(T,w)|{w})&set(Z) for w in B}
        def labels(U):
            return {x:S&U for x,S in L.items() if S&U}
        def mixed(w):
            return len({colors[x] for x in labels(sub[w])})>=2
        w=max((w for w in B if mixed(w)),key=depths.get)
        U=set(sub[w])
        if isinstance(w,tuple):
            U.update(T.predecessors(w))
            center=set(B[w])
            C["block centers"]+=1
        else:
            center={w}
            C["site centers"]+=1
        assert center<=U
        H=Z.subgraph(U).copy()
        assert nx.is_connected(H)
        losses=[u for u in H if H.degree(u)<Z.degree(u)]
        assert len(losses)<=1
        C["single lost joints"]+=bool(losses)
        for part in nx.connected_components(H.subgraph(U-center)):
            assert len({colors[x] for x in labels(part)})<=1
            assert len(set(nx.node_boundary(H,part))&center)==1
        V=labels(U)
        Tm=prices(H,V)
        proj={x:set() for x in V}
        for x,S in V.items():
            for u in S:
                if u in center:
                    proj[x].add(u)
                else:
                    block=nx.node_connected_component(H.subgraph(U-center),u)
                    proj[x].update(set(nx.node_boundary(H,block))&center)
        C["multiple projections"]+=sum(len(A)>1 for A in proj.values())
        assert all(P[i,j][0]<=d<=p<=P[i,j][1] for (i,j),(d,p) in Tm.items())
        K=nx.Graph()
        K.add_nodes_from(V)
        for t in sorted(set(p for d,p in Tm.values())):
            old=set(nx.node_connected_component(K,min(V)))
            K.add_edges_from((i,j) for (i,j),(d,p) in Tm.items() if p==t)
            if nx.is_connected(K):
                break
        assert len(old)<len(V)
        assert t>=b
        for x in V:
            assert min(Tm[x,y][1] for y in V if colors[x]!=colors[y])<=2*t
        active=set.union(*proj.values())
        if len(active)>1:
            assert any(len(proj[x]|proj[y])>1 for x,y in K.edges())
            assert nx.diameter(H.subgraph(center))<=2*t
        for x in old:
            for y in V.keys()-old:
                d,p=Tm[x,y]
                assert colors[x]!=colors[y] and d<=6*t and t<=p<=R*d
                C["proper crossing pairs"]+=1
        D=min(Tm[x,y][0] for x in old for y in V.keys()-old)
        Pcut=max(Tm[x,y][1] for x in old for y in V.keys()-old)
        assert D>=b and Pcut<=6*R**2*D


if __name__=="__main__":
    for G in nx.graph_atlas_g():
        n=len(G)
        if n<1 or n>6 or G.number_of_edges()>8 or not nx.is_connected(G):
            continue
        for i in range(3):
            L={n+j:set(rng.sample(list(G),rng.randint(1,min(n,3))))
               for j in range(rng.randint(2,5))}
            verify(G,L,{x:x for x in L})
        if n>1:
            S=rng.sample(list(G), min(n,4))
            L={n+j:{v} for j,v in enumerate(S)}
            L[2*n]=set(L[n])
            verify(G,L,{x:x if x!=2*n else n for x in L})
    for name,k in sorted(C.items()):
        print(name,k)
    print("PASS. This tests the finite mixed-block reduction only.")
