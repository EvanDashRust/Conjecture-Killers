"""Cut restoration at a cycle, with true internal lows and actual outside sites."""
from collections import Counter
from itertools import combinations
from random import Random
from fractions import Fraction as F
import networkx as nx

rng=Random(640053)
counts=Counter()


def from_set(G,A,S):
    H=G.subgraph(set(G)-S)
    U=set(S)
    for C in nx.connected_components(H):
        if C&A:
            U.update(C)
    return U


def once(G,A,B):
    # All vertex capacities one, including the ends.
    H=nx.DiGraph()
    s,t=-1,-2
    H.add_nodes_from([s,t])
    for i in G:
        H.add_edge(2*i,2*i+1,capacity=1)
    for i in A:
        H.add_edge(s,2*i,capacity=100)
    for i in B:
        H.add_edge(2*i+1,t,capacity=100)
    for i,j in G.edges:
        H.add_edge(2*i+1,2*j,capacity=100)
        H.add_edge(2*j+1,2*i,capacity=100)
    v,(R,T)=nx.minimum_cut(H,s,t)
    S={i for i in G if 2*i in R and 2*i+1 in T}
    assert len(S)==v<=len(A)
    F=from_set(G,A,S)
    assert A<=F and not (F-S)&B
    assert nx.node_boundary(G,F-S)<=S
    if len(G)<=9:
        for sz in range(v):
            for L in combinations(G,sz):
                assert (from_set(G,A,set(L))-set(L))&B
                counts["strictly smaller cuts rejected"]+=1
    return S,F


def cuts():
    for i in range(400):
        n=rng.randint(5,17)
        G=nx.gnp_random_graph(n,rng.random()/3,seed=rng)
        A=set(range(rng.randint(3,min(8,n))))
        nx.add_cycle(G,sorted(A))
        J=G.subgraph(A|{v for v in G if rng.randrange(2)})
        low={i for i in J if J.degree(i)<3}
        S,F=once(J,A,low)
        assert set(i for i,d in J.subgraph(F).degree if d<3)<=S
        counts["cycle-site losses restored"]+=len(S&A)
        S,F=once(G,A,set(G)-set(J))
        assert len(F)<=len(J)+len(S)
        assert set(i for i,d in G.subgraph(F).degree if d<3)<=S|{i for i,d in G.degree if d<3}
        counts["two physical cut tests"]+=2


def exponents():
    for i in range(2,101):
        d=F(1,i)
        for k in range(91):
            a=d/(1-d)*k/100
            b=1-a*(1-d)/d
            assert b*d+(1+a)*(1-d)==1
            assert 1+a-b==a/d
            counts["exposure exponents"]+=1


if __name__=='__main__':
    cuts()
    exponents()
    for k,v in sorted(counts.items()):
        print(k,v)
