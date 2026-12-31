"""Test first-hit routing and levels on finite 3-connected hosts."""
import networkx as nx
from itertools import combinations
from random import Random
from collections import Counter
R=Random(640081)
T=Counter()
def route(W,s,t,A,B):
    # Literal disjointness test by enumerating only the approach to A.
    def visit(p,other):
        x=p[-1]
        if x in A:
            U=W.subgraph(set(W)-set(p))
            Y=nx.node_connected_component(U,other)&B
            if Y:
                return p,nx.shortest_path(U,other,min(Y))
            return None
        for y in sorted(W[x]):
            if y!=other and y not in p:
                z=visit(p+[y],other)
                if z:return z
    return visit([s],t) or visit([t],s)

def test(G,H,s,t):
    # Each exterior piece stores its open vertices and its H contacts.
    T['subgraphs']+=1
    pieces=[]
    for O in nx.connected_components(G.subgraph(set(G)-set(H))):
        pieces.append((O,{x for y in O for x in G[y] if x in H}))
    for x,y in G.subgraph(H).edges:
        if not H.has_edge(x,y):pieces.append((set(),{x,y}))
    V={s,t}&set(H)
    for O,A in pieces:
        if O&{s,t}:V.update(A)
    assert V
    r=R.choice(sorted(V))
    f=nx.single_source_shortest_path_length(H,r)
    b=max(f[x] for x in V)
    v=max(H,key=f.get)
    walk=nx.shortest_path(G,v,r)
    paid=set()
    prev={}
    last=set(H)
    chosen=Counter()
    maxdiff=0
    for a in range(b,f[v]):
        F=nx.node_connected_component(H.subgraph([x for x in H if f[x]>a]),v)
        assert F<last
        last=F
        W=H.subgraph(set(H)-F).copy()
        A={x for x in W if set(H[x])&F}
        assert A and min(f[x] for x in A)==max(f[x] for x in A)==a
        B=set()
        cand={}
        for i,(O,C) in enumerate(pieces):
            if not C&F:
                W.add_edges_from([(x,y) for x in O for y in G[x] if y in O|C])
                if not O:W.add_edge(*sorted(C))
                continue
            assert not O&{s,t}
            h=max(C&F,key=f.get)
            T['varying maxima']+=int(i in prev and f[h]<prev[i])
            assert f[h]<=prev.get(i,f[h])
            prev[i]=f[h]
            for y in C-F:
                B.add(y)
                cand[y]=i,h
        if not B:
            i=next(j for j,(x,y) in enumerate(zip(walk,walk[1:])) if x in F and y not in F)
            assert H.has_edge(walk[i],walk[i+1]) and i not in paid
            paid.add(i);T['no crossing']+=1
            continue
        assert nx.is_connected(W) and {s,t}<=set(W)
        P,Q=route(W,s,t,A,B)
        assert set(P).isdisjoint(Q)
        x,y=P[-1],Q[-1]
        l=min(set(H[x])&F)
        i,h=cand[y]
        O,C=pieces[i]
        if O:
            j=min(set(G[y])&O);k=min(set(G[h])&O)
            D=[y]+nx.shortest_path(G.subgraph(O),j,k)+[h]
        else:D=[y,h]
        assert set(D[1:-1])<=O
        E=set(P+Q+D[:-1])
        J=H.copy()
        for q in (P,Q,D):nx.add_path(J,q)
        X=nx.shortest_path(J.subgraph(set(J)-E),h,l)
        Z=Q+D[1:]+X[1:]+P[::-1]
        assert len(Z)==len(set(Z)) and nx.is_simple_path(G,Z)
        g=f[h]-a-1
        p=next(x for x in X if f[x]==f[h]-g//2)
        dist=nx.single_source_shortest_path_length(J,p)
        assert p in F and min(dist[x] for x in E|{l,h})>=g//2
        maxdiff=max(maxdiff,g+1)
        chosen[i]+=1
        T['linked']+=1
        T['positive distance tests']+=int(g>=2)
        T['open connected piece']+=int(bool(O))
    assert f[v]<=b+len(walk)-1+len(chosen)*maxdiff
    assert all(k<=maxdiff for k in chosen.values())

for B in nx.graph_atlas_g():
    if len(B)<4 or min(dict(B.degree()).values())<3 or nx.node_connectivity(B)<3:continue
    for _ in range(5):
        G=B.copy();s,t=R.choice(sorted(G.edges))
        G.remove_edge(s,t)
        H=G.copy()
        H.remove_nodes_from([u for u in G if u not in (s,t) and R.random()<.25])
        H.remove_edges_from([e for e in H.edges if R.random()<.29])
        H=H.subgraph(max(nx.connected_components(H),key=len)).copy()
        test(G,H,s,t)

for n in range(8,38):
    G=nx.wheel_graph(n)
    H=nx.path_graph(range(1,n))
    test(G,H,1,3)
    # The omitted rim edges now give some overlapping bridges.
    for _ in range(4):
        D=G.copy()
        for j in range(9):
            x,y=R.sample(range(1,n),2)
            if {x,y}!={1,3}:D.add_edge(x,y)
        test(D,H,1,3)

# Losing a tall side branch can change the maximizing contact.
for n in range(14,35):
    H=nx.path_graph(range(1,2*n+1))
    nx.add_path(H,[5,*range(2*n+1,3*n+1)])
    G=H.copy()
    G.add_edges_from((p,v) for p in (0,-1) for v in H)
    G.add_edges_from([(-2,1),(-2,n-2),(-2,3*n)])
    test(G,H,1,3)
assert T['varying maxima']>0
for k,n in sorted(T.items()):print(k,n)
