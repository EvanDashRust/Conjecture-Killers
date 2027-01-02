"""Physical coverage ledger, contact inheritance, and sub-square costs."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import random
import networkx as nx


stats=Counter()
rng=random.Random(843)


def expansion(F):
    n=len(F)
    return min(Fraction(len(nx.node_boundary(F,X)),len(X)) for k in range(1,n//2+1)
               for X in combinations(F,k))


def leaf(X, G, cuts):
    if len(G)<3:
        return
    a=expansion(G)
    T=set(nx.articulation_points(G))
    Z={x for x in G if G.degree[x]<3 or X.degree[x]!=G.degree[x]}
    for K in nx.biconnected_components(G):
        if len(K)<3:
            continue
        A=expansion(G.subgraph(K))
        assert A>=a/(1+a)
        outside=G.subgraph(set(G)-K)
        groups={}
        for U in nx.connected_components(outside):
            contact=set(nx.node_boundary(G,U))
            assert len(contact)==1
            v=next(iter(contact))
            groups.setdefault(v,set()).update(U)
        assert all(U&Z for U in groups.values())
        b=len(Z)
        marks=K&(Z|T)
        assert all(G.degree[v]==X.degree[v] and G.subgraph(K).degree[v]==G.degree[v]
                   for v in K-marks)
        assert len(marks)<=b
        assert sum(1+len(U&Z) for U in groups.values())<=2*b
        if max(map(len,groups.values()),default=0)<=len(G)//2:
            assert all(a*len(U)<=1 for U in groups.values())
            stats["centroid-sized groups"]+=1
        stats["block expansion and missing stars"]+=1
    for U in cuts:
        U=set(U)
        T=set(nx.node_boundary(G,U))
        D=set(G)-U-T
        if D and U:
            assert sum(len((T|Z)&v) for v in [U|T,D|T]) <= len(Z)+2*len(T)
            assert all(set(G[x]) <= U|T for x in U)
            assert all(set(G[x]) <= D|T for x in D)
            stats["star split occurrences"]+=1


def controls():
    for _ in range(8000):
        eps=Fraction(rng.randint(1,199),1000)
        c=eps/16
        m=rng.randrange(4,10**7)
        b=rng.randrange(1,m)
        x=rng.randint(1,m//2)
        alpha=Fraction(1,rng.randint(9,300))
        y=int((alpha+c*Fraction(b,m))*x)
        assert 4*y<=x
        assert max(x+y,m-x)<=m-Fraction(x,2)
        factor=1-eps*x/(2*m)
        assert (b+2*y)*factor<=b+2*alpha*x
        # At a large fanout the parameters enforce these ratio bounds.
        base=1/(1+eps/2)   # 2^-eps <= 1/(1+eps/2)
        reserve=(1-base)/8
        assert base+2*reserve<1
        stats["mark potential rows"]+=1
    for j in range(1,301):
        de=Fraction(j,1200)
        q=1+1/(1-de)
        rho=de*q/(q+1-de)
        eta=(de/4)**2/800000
        a=1-1/(2+eta)
        gamma=(2*a-1)/2
        J=(1-gamma)/(a-gamma)
        t=1/J
        xi=(t-Fraction(1,2))/2
        assert xi>0 and t>Fraction(1,2)+xi
        assert a>Fraction(1,2)
        assert J*(a-gamma)==1-gamma
        assert (1-a)/a==1/(1+eta)
        b=1-a
        g=lambda r:r+rho*((1+1/q)*r-1/q)
        r0=(q+1+de)/(2*(q+1+de*q))
        rs=(q+1)/(2*(q+1)+de*(q-1))
        rb=(b*(q+1-de)+de)/(q+1+de*q)
        assert g(r0)==Fraction(1,2) and g(rs)+rs==1
        assert 1/q<rs<Fraction(1,2) and g(rb)==b and max(rb,1/q)<b
        assert rs==1/(2+de/(3-2*de))
        assert g(Fraction(1,2)-de/16)>Fraction(1,2)+de/16
        stats["exact tradeoffs at small positive powers"]+=1


if __name__=="__main__":
    assert __debug__
    for X in nx.graph_atlas_g():
        if 3<=len(X)<=7 and nx.is_biconnected(X):
            remove=[()] + [(j,) for j in X]
            for rem in remove:
                G=X.subgraph(set(X)-set(rem)).copy()
                cuts=[tuple(rng.sample(sorted(G),rng.randint(1,len(G)//2))) for _ in range(8)]
                leaf(X,G,cuts)
    for k in range(2,8):
        G=nx.windmill_graph(k,3)
        H=G.copy()
        H.add_node(-1)
        H.add_edges_from((x,-1) for x in G if G.degree(x)==2)
        assert nx.is_biconnected(H)
        leaf(H,G,[(0,)])
    controls()
    for j,v in sorted(stats.items()):
        print(j, v)
    print("PASS. Mark costs, exact rates and induced-block geometry.")
