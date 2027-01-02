"""Finite checks for the label support, articulation bags and angular transfer.

The examples are deliberately ordinary graphs, not assumed to avoid dyadics.
Run python -B expander_port_pressure_check.py.
"""
from itertools import combinations
from random import Random

import networkx as nx


def incidence(X,Y):
    F=X.subgraph(Y).copy()
    opens={}
    for idx,U in enumerate(nx.connected_components(X.subgraph(set(X)-Y))):
        tag=idx+len(X)+1
        assert tag not in X
        opens[tag]=set(U)
        F.add_node(tag)
        F.add_edges_from((tag,v) for v in nx.node_boundary(X,U))
    return F,opens


def enlarged(X,Y,F,opens,Q):
    old=set()
    n=0
    for tag in Q-Y:
        names={tag}
        for group in nx.connected_components(F.subgraph(set(F)-Q)):
            if tag in nx.node_boundary(F,group):
                names.update(group)
        U=set().union(*(opens[v] if v in opens else {v} for v in names))
        assert not old & U
        old.update(U)
        labels=set(F[tag]) & Q
        assert nx.is_connected(X.subgraph(U))
        assert set(nx.node_boundary(X,U))==labels
        assert labels <= set(nx.node_connected_component(X.subgraph(set(X)-U),min(labels)))
        n+=1
    return n


def bags(X,Y,F,opens,D,rng):
    groups=list(nx.biconnected_components(F))
    groups+=[{v} for v in nx.isolates(F)]
    pairs={}
    for Q in groups:
        for v in Q-Y:
            U=opens[v]
            for x,y in combinations(sorted(set(F[v]) & Q),2):
                assert nx.has_path(X.subgraph(set(X)-U),x,y)
                p=nx.shortest_path(X.subgraph(U|{x,y}),x,y)
                if (x,y) not in pairs or len(p)<len(pairs[x,y]):
                    pairs[x,y]=p
    covered=set()
    P=X.subgraph(Y).copy()
    charge={x:{x} for x in Y}
    for (x,y),path in pairs.items():
        if len(path)>D+1:
            covered.add(rng.choice([x,y]))
            continue
        nx.add_path(P,path)
        for v in path[1:-1]:
            charge.setdefault(v,set()).update((x,y))
    for tag,U in opens.items():
        for v in U:
            assert charge.get(v,set())<=set(F[tag])
    _,tree=nx.approximation.treewidth_min_fill_in(P)
    T=nx.Graph()
    content={v:{v} if v in Y else set(F[v]) for v in F}
    T.add_nodes_from(F)
    for j,Q in enumerate(groups):
        for B in tree:
            T.add_node((j,B))
            content[j,B]=Q & (covered|set().union(*(charge[v] for v in B)))
        T.add_edges_from(((j,a),(j,b)) for a,b in tree.edges)
        for v in sorted(Q):
            target=content[v]&Q
            chosen=next(B for B in tree if target<=content[j,B])
            T.add_edge(v,(j,chosen))
    assert nx.is_forest(T)
    for y in Y:
        assert nx.is_connected(T.subgraph({v for v in T if y in content[v]}))
    for x,y in X.subgraph(Y).edges:
        assert any(x in W and y in W for W in content.values())
    # Check projection at every bag, not just at a weighted centroid.
    for cut in T:
        removed=content[cut]
        parts={v:i for i,p in enumerate(nx.connected_components(T.subgraph(set(T)-{cut})))
               for v in p}
        for G in nx.connected_components(X.subgraph(set(X)-removed)):
            if G & Y:
                assigned=(G&Y)|{v for v,U in opens.items() if G&U}
                assert cut not in assigned
                assert len({parts[v] for v in assigned})==1
    return len(groups),len(pairs),len(T)


def projection():
    rng=Random(35347)
    counts=[0]*4
    for _ in range(125):
        n=rng.randint(6,16)
        X=nx.Graph()
        X.add_nodes_from(range(n))
        for j in range(1,n):
            X.add_edge(j,rng.randrange(j))
        for i,j in combinations(range(n),2):
            if rng.randrange(9)==0:
                X.add_edge(i,j)
        Y=set(rng.sample(range(n),rng.randint(2,n-1)))
        F,opens=incidence(X,Y)
        for Q in nx.biconnected_components(F):
            if len(Q)>2:
                counts[0]+=enlarged(X,Y,F,opens,Q)
        checks=bags(X,Y,F,opens,rng.randint(2,5),rng)
        for j,c in enumerate(checks):
            counts[j+1]+=c
    assert counts[3]>=1000
    print("enlarged regions, groups, pairs; all bag cuts passed",*counts[:3])


def angles():
    total=0
    for n in (80,160,320):
        for k in range(1,6):
            X=nx.Graph()
            x,y=(0,1)
            hidden=set(range(2,2+k))
            Y=hidden|{x,y}
            paths=[]
            next_site=k+2
            for _ in range(2):
                p=list(range(next_site,next_site+n))
                next_site+=n
                nx.add_path(X,[x]+p+[y])
                for j,u in enumerate(p):
                    X.add_edge(u,2+j%k)
                paths.append(p)
            F,opens=incidence(X,Y)
            assert nx.is_biconnected(F)
            Q=set(F)
            assert enlarged(X,Y,F,opens,Q)==2
            for p in paths:
                assert nx.shortest_path_length(X.subgraph(set(p)|{x,y}),x,y)==n+1
                i=n//2
                j=i+n//8
                for z in hidden:
                    feet=sorted(set(X[z]) & set(p[i:j+1]))
                    if len(feet)<2:
                        continue
                    a,b=feet[0],feet[-1]
                    assert nx.shortest_path_length(X.subgraph(set(X)-hidden),a,b)==b-a
                    total+=1
                tree=Y|set(p[:k])|{p[-1]}
                assert nx.is_connected(X.subgraph(tree))
                assert nx.shortest_path_length(X.subgraph(set(X)-tree),p[k],p[-2])==n-k-2
    print("common-puncture turns",total)


if __name__=="__main__":
    projection()
    angles()
