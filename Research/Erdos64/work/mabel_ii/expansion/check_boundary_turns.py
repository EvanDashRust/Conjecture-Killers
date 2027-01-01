"""Geometry and integer checks of boundary_turns and serial_neighborhood.
All examples are local controls. They need not avoid powers of two.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
import networkx as nx

rng=Random(173909)
stats=Counter()


def compressed(p,x,y):
    M=set(p)-set(p[y])-{x,y}
    out=[]
    for a,b in combinations(p,2):
        for U in nx.connected_components(p.subgraph(set(p)-{a,b})):
            if U<=M:out.append(U)
    W=[u for u in out if not any(u<v for v in out)]
    H=p.copy()
    for U in W:
        neigh=set().union(*(set(p[z]) for z in U))-U
        assert len(neigh)==2
        a,b=neigh
        H.remove_nodes_from(U)
        H.add_edge(a,b)
    for block in nx.biconnected_components(p.subgraph(set(p)-{y})):
        old=set(block)&set(H)
        if len(old)<2:continue
        for a,b in combinations(H,2):
            S=old-{a,b}
            if len(S)<2:continue
            assert S<=nx.node_connected_component(H.subgraph(set(H)-{a,b}),min(S))
            stats["compressed block cuts"]+=1


def atlas():
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_biconnected(g):continue
        x,y=rng.choice(list(g.edges))
        compressed(g,x,y)
        compressed(g,y,x)
        stats["anchors"]+=2


def tokens(m):
    G=nx.Graph()
    arms={}
    labels=list(range(-4,0))
    codes={}
    # Prescribed attachments away from all variable interiors.
    for j in range(m):
        P=[j,100+j,200+j,j+1]
        nx.add_path(G,P)
        G.add_edge(j,200+j)
        arms[j]=([j,200+j,j+1],P)
    for j in range(m+1):
        branch=[j]+list(range(1000+j*10,1000+j*10+rng.randint(1,5)))
        nx.add_path(G,branch)
        for dest in rng.sample(labels,rng.randint(1,3)):
            t=(branch[-1],dest)
            G.add_edge(*t)
            codes[t]=(j,branch)
    good=nx.Graph()
    good.add_nodes_from(codes)
    r=(m-2)//4
    for (i,x),(j,y) in combinations(codes,2):
        a,A=codes[i,x]
        b,B=codes[j,y]
        if b-a<2*r+1:continue
        prices=set()
        for bit in product((0,1),repeat=2*r+1):
            path=[x]+A[::-1]
            for k in range(a,b):
                choice=bit[k-a] if k-a<len(bit) else 0
                path+=arms[k][choice][1:]
            path+=B[1:]+[y]
            if x==y:
                assert len(path)>3 and nx.is_simple_path(G,path[:-1])
                assert G.has_edge(path[-2],path[0])
                stats["physical closed turns"]+=1
            else:
                assert nx.is_simple_path(G,path)
                stats["physical open turns"]+=1
            assert path[1]==i and path[-2]==j
            prices.add(len(path)-1)
        assert len(prices)==2*r+2 and max(prices)-min(prices)==2*r+1
        for h in range(1,r+2):
            assert len({z%h for z in prices})==h
        good.add_edge((i,x),(j,y))
    assert nx.is_connected(good) and nx.diameter(good)<=3
    active={y for x,y in codes}
    for k in range(1,len(active)):
        for U in combinations(sorted(active),k):
            assert any((x in U)!=(y in U) for (_,x),(_,y) in good.edges)
            stats["label splits"]+=1
    stats["token systems"]+=1


def arithmetic():
    for _ in range(1800):
        v=rng.randrange(6,35)
        a=rng.randrange(2,v//2)
        b=rng.randrange(a+1,v)
        e=rng.randrange(1,14)
        p=v*16*(e+1)+rng.randrange(6*v)
        k=p//(2*v)
        assert k>=2 and v*k<p
        assert 4*v*(k*(a+1)-1-e)>=p and 4*v*(p+1-k*(b+1))>=p
        stats["donor clearances"]+=1
    # Exhaust a translation of a trimmed interval over an arbitrary menu,
    # and every threshold shift of its own new price inside the hull.
    for mask in range(1,1<<9):
        U=[x for x in range(9) if (mask>>x)&1]
        if len(U)<2:continue
        g=max(y-x for x,y in zip(U,U[1:]))
        for W in range(g-1,g+4):
            S={u+x for u in U for x in range(W+1)}
            assert len(S)==W+U[-1]-U[0]+1
            for a in range(U[0],U[-1]+1):
                assert set(range(a-(a-U[0]),a+W+(U[-1]-a)+1))<=S
                stats["joint clearances"]+=1
            if W==g-1 and W>0:
                old={u+x for u in U for x in range(W)}
                assert len(old)<W+U[-1]-U[0]
                stats["one-step failures"]+=1


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    atlas()
    for i in range(18):tokens(6+4*(i%2))
    arithmetic()
    for k,x in sorted(stats.items()):print(k,x)
    print("PASS")
