"""Finite checks for compact matching components and their price budgets.

Run python -B expander_compact_tail_check.py. The constructions here are
ordinary graphs. No example is assumed to give the asymptotic inputs.
"""
from fractions import Fraction as F
from itertools import pairwise
from random import Random

import networkx as nx


def core_test():
    rng=Random(347181)
    count=cores=branches=0
    for _ in range(180):
        h=rng.randint(3,8)
        X=nx.Graph()
        X.add_nodes_from(range(h))
        X.add_edges_from((i,(i+1)%h) for i in range(h))
        z=list(range(h,h+3))
        X.add_edges_from(pairwise(z))
        # Each link of a ring gets some ordinary private material and
        # several components joined only at one current through site.
        cells=[]
        for i in range(h):
            j=(i+1)%h
            n=len(X)
            m=rng.randrange(2,5)
            U=[i]+list(range(n,n+m))+[j]
            X.add_edges_from(pairwise(U))
            for a,b in pairwise(U[1:-1]):
                c=len(X)
                X.add_edge(a,c)
                X.add_edge(b,c)
                U.append(c)
            cells.append((i,j,U))
            for q in range(rng.randrange(1,4)):
                a=rng.choice(U[1:m+1])
                path=[a]+list(range(len(X),len(X)+rng.randrange(1,5)))
                X.add_edges_from(pairwise(path))
                X.add_edge(path[-1],rng.choice(z))
                U.extend(path[1:])
        old=set(X)-set(z)
        for i,j,U in cells:
            J=X.subgraph(U).copy()
            K=next(B for B in nx.biconnected_components(J) if i in B and j in B)
            terminals=set().union(*(set(path) for path in nx.all_simple_paths(J,i,j)))
            assert K==terminals
            assert nx.has_path(X.subgraph((old-set(U))|{i,j}),i,j)
            outside=X.subgraph((old-set(U))|{i,j}).copy()
            outside.remove_edge(i,j)
            assert nx.has_path(outside,i,j)
            charged=set()
            for V in nx.connected_components(J.subgraph(set(U)-K)):
                labels=set(nx.node_boundary(X,V))
                y=labels&set(z)
                x=labels-set(z)
                assert len(x)==1 and x<=K-{i,j} and y
                charged.update(x)
                branches+=1
            for v in K:
                if set(X[v])-K:
                    assert v in {i,j}|charged or set(X[v])&set(z)
            assert len(charged)<=sum(len(set(X[t])&set(U)) for t in z)
            cores+=1
        count+=1
    return count,cores,branches


def distances():
    # Separate long paths ending at a common remote label, with other
    # contacts to the deletion. Deleting them restores genuine distances.
    k=6
    tests=0
    for D in (20,40,80):
        U=set(range(k))
        H=nx.complete_graph(k)
        labels=[D*10+i for i in range(2*D)]
        H.add_nodes_from(labels)
        paths=[]
        for i in range(k):
            p=[D*100+2*D*i+j for j in range(D+1)]
            H.add_edge(i,p[0])
            H.add_edges_from(pairwise(p))
            H.add_edges_from((v,labels[j]) for j,v in enumerate(p))
            paths.append(p)
        F=set(labels)|U
        G=H.subgraph(set(H)-F)
        paid=set()
        for p in paths:
            assert nx.shortest_path_length(G,p[0],p[-1])==D
            low=set(nx.single_source_shortest_path_length(G,p[0],D//4))
            assert paid.isdisjoint(low)
            paid.update(low)
            for i in range(D//10+1):
                assert any(v in F for v in H[p[i]])
                tests+=1
        assert len(paid)==k*(1+D//4)
    return tests


def exponents():
    from math import ceil
    tested=0
    for b in range(1,101):
        beta=F(b,100)
        J=ceil(16/beta)+5
        for i in range(1,64):
            w=F(i,64*16*J)
            assert w+F(2,5)<1
            assert 3*w<F(1,8)
            assert w+w<F(1,8)
            assert F(1,8)+w<F(1,4)<F(2,5)
            assert F(1,4)-J*w>F(3,16)>F(1,8)
            assert F(1,8)<F(1,5)<F(1,4)
            tested+=1
    return tested


if __name__=="__main__":
    print("hosts, through cores and single-joint branches",*core_test())
    print("disjoint initial distances",distances())
    print("strict exponent checks",exponents())
