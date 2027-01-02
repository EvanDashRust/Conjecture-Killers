"""Finite checks. Run python -B shared_clock_tripods_check.py with NetworkX."""
from itertools import combinations,product
from math import log
from random import Random
import networkx as nx

rng=Random(61181)


def four(v):
    a,b,c,d=v
    return abs(a-c)+abs(b-d)-abs(a-b)-abs(c-d)


def identity():
    cases=0
    for v in product(range(7),repeat=4):
        N=four(v)
        if N<=0:
            continue
        for j in range(1,8):
            if list(v)==sorted(v):
                w=list(v)
                w[1]+=j
            elif list(v)==sorted(v,reverse=True):
                w=list(v)
                w[2]+=j
            else:
                continue
            assert four(w)<N
            cases+=1
    return cases


def robust():
    tested=0
    for n in range(4,120):
        for a in range(1,n//2):
            for d in range(3):
                for t in range(5):
                    b=n-a-d-t
                    if b<a or a+d+t<3 or t>=a/(8*log(2*n)):
                        continue
                    gamma=1+1/log(2*n)
                    z=n-2
                    assert ((a+d+t-2)/z)**gamma+((b+d+t-2)/z)**gamma+(2-d)/(100*z)<1
                    tested+=1
    return tested


def expand(triples):
    h=6
    if triples:
        sets = [tuple(rng.sample(range(h),3)) for _ in range(45)]
    else:
        sets = list(combinations(range(h),2))
    labels = {v:{} for v in range(h)}
    for i,A in enumerate(sets):
        double = None if triples else rng.choice(A)
        for v in A:
            labels[v][i]=sorted(rng.sample(range(7),1+(v==double)))
    locked={}
    drop=set()
    if not triples:
        for v,A in labels.items():
            f=min(A,key=lambda e:A[e][0])
            l=max((e for e in A if e!=f),key=lambda e:A[e][-1])
            locked[v,f]=A[f][0]
            locked[v,l]=A[l][-1]
            drop |= {f,l}
    G=nx.Graph()
    for v,A in labels.items():
        places=set()
        for e in A:
            if e in drop:
                A[e]=[locked.get((v,e),A[e][0])]
            places.update(A[e])
        nx.add_path(G,[(v,x) for x in sorted(places)])
    for e,A in enumerate(sets):
        tips=[(v,x) for v in A for x in labels[v][e]]
        if e in drop:
            G.add_edge(*tips)
        else:
            for x in tips:
                G.add_edge(("c",e),x)
    for x in list(G):
        if G.degree(x)==2:
            a,b=tuple(G[x])
            assert not G.has_edge(a,b)
            G.remove_node(x)
            G.add_edge(a,b)
    assert min(dict(G.degree).values())>=3
    assert nx.node_connectivity(G)>=3
    for _ in range(40):
        T=G.copy()
        d=rng.randint(0,2)
        T.remove_nodes_from(rng.sample(list(T),d))
        T.remove_edges_from(rng.sample(list(T.edges),2-d))
        assert nx.is_connected(T)
    return len(G)


if __name__=="__main__":
    print("Monotone comparisons",identity())
    print("Mixed cut inequalities",robust())
    for triples in (False,True):
        sizes=[expand(triples) for _ in range(25)]
        print("Three distinct bins",triples,"examples",len(sizes),"surviving sites",sum(sizes))
