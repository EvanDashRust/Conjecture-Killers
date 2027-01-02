"""Check two-chain gating and the factor-two interval phase arithmetic."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, floor
from random import Random
import networkx as nx

rng=Random(20270106)
counts=Counter()


def chain(i):
    H=nx.Graph()
    x=(i,0)
    v=x
    for k in range(rng.randint(1,5)):
        w=(i,k+1)
        if rng.choice([0,1]):
            H.add_edge(v,w)
        else:
            for j in range(rng.randint(2,3)):
                l=rng.randint(1,4)
                Q=[v]+[(i,k,j,u) for u in range(1,l)]+[w]
                nx.add_path(H,Q)
        v=w
    return nx.relabel_nodes(H,{v:"z"}), x


for _ in range(500):
    S=[chain(k) for k in (1,2)]
    S.sort(key=lambda q:nx.shortest_path_length(q[0],q[1],"z"))
    (G1,i),(G2,j)=S
    X=nx.compose(G1,G2)
    t=rng.randint(1,10)
    nx.add_path(X,[i]+list(range(t-1))+[j])
    d=nx.shortest_path_length(G1,i,"z")
    e=nx.shortest_path_length(G2,j,"z")
    assert d<=e and nx.is_biconnected(X)
    assert nx.shortest_path_length(X,j,"z")==min(d+t,e)
    assert set(map(frozenset,X.subgraph(G1).edges))==set(map(frozenset,G1.edges))
    misses=[x for x in G1 if G1.degree(x)<X.degree(x)]
    assert set(misses)=={i,"z"}
    dz=nx.single_source_shortest_path_length(X,"z")
    for Q in nx.all_simple_paths(X,i,"z"):
        if all(dz[v]<d for v in Q[1:-1]):
            assert all(v in G1 for v in Q)
            counts["open-ball paths kept"]+=1
        elif any(v not in G1 for v in Q):
            counts["companion paths excluded"]+=1
    counts["two-chain host tests"]+=1

for eps in [Fraction(1,k) for k in (1001,1500,2500,4000)]:
    for _ in range(2500):
        d=rng.randint(ceil(20/eps),2**26)
        D=1 << (ceil((1+2*eps)*d)-1).bit_length()
        bottom,top=ceil((1+eps)*d),floor((2-eps)*d)
        if D<=(2-2*eps)*d:
            assert D-floor(eps*d)>=bottom and D+floor(eps*d)<=top
            assert 2*floor(eps*d)+1>=eps*d
            counts["self certifications"]+=1
        else:
            P=D//2
            assert abs(Fraction(d,P)-1)<=3*eps
            assert bottom<=ceil((1+8*eps)*P)<=floor((2-8*eps)*P)<=top
            counts["aligned remaining powers"]+=1
    for i,j in product(range(17,40),range(17,40)):
        if i<j:
            continue
        P,p=1<<i,1<<j
        low=ceil((1+8*eps)*P)+ceil((1+8*eps)*p)
        high=floor((2-8*eps)*P)+floor((2-8*eps)*p)
        aim=4*P if P==p else 2*P
        assert low+P//4<=aim<=high+ceil(30*eps*P)
        counts["dyadic pair windows"]+=1

for name in sorted(counts):
    print(name,counts[name])
