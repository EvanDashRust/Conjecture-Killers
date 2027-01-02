"""Finite root, tree and exponent tests. Run python -B expander_root_check.py.

Open test sites stand for an adjustment. The test concerns attachment
and path combinatorics only, not a numerical or dyadic comparison.
"""
from fractions import Fraction as F
from random import Random

import networkx as nx


def prefixes():
    inside=outside=0
    for X in nx.graph_atlas_g():
        if not 4<=len(X)<=6 or not nx.is_biconnected(X):
            continue
        for cycle in nx.cycle_basis(X):
            C=set(cycle)
            for v in sorted(set(X)-C):
                if X.degree(v)!=2:
                    continue
                for a in sorted(X[v]):
                    b=next(i for i in X[v] if i!=a)
                    for x in sorted(C):
                        H=X.subgraph((set(X)-C-{v})|{x})
                        if a not in H:
                            continue
                        paths=nx.all_simple_paths(H,x,a) if x!=a else [[x]]
                        for path in paths:
                            P=set(path)
                            T=P|C
                            W=nx.node_connected_component(X.subgraph(set(X)-T),v)
                            if set(nx.node_boundary(X,W))<=P:
                                D=P.copy()
                                for part in nx.connected_components(X.subgraph(set(X)-T)):
                                    if set(nx.node_boundary(X,part))<=P:
                                        D.update(part)
                                portals={j for j in P if set(X[j])-D}
                                assert portals-{x}
                                good=False
                                for q in portals-{x}:
                                    if not any(v in z for z in nx.all_simple_paths(X.subgraph(D),x,q)):
                                        continue
                                    K=X.subgraph(set(X)-D|{q})
                                    assert (C-{x})<=nx.node_connected_component(K,q)
                                    good=True
                                assert good
                                inside+=1
                            else:
                                K=X.subgraph(set(X)-P-{v})
                                assert (C-{x})<=nx.node_connected_component(K,b)
                                outside+=1
    return inside,outside


def groups():
    rng=Random(928814)
    protected=cherries=0
    for _ in range(400):
        n=rng.randint(5,55)
        leaves=[rng.randrange(n) for _ in range(3*n)]
        upward=[[0]]
        for i in range(1,n):
            upward.append([i]+upward[rng.randrange(i)])
        Delta=max(sum(j in P[:2] and j!=P[0] for P in upward)
                  +leaves.count(j)+1 for j in range(n))
        for threshold in (2,3,6):
            active=list(range(len(leaves)))
            used=set()
            seen=0
            for j in sorted(range(n),key=lambda i:len(upward[i]),reverse=True):
                touches=[i for i in active if j in upward[leaves[i]]]
                if len(touches)<threshold and j:
                    continue
                assert len(touches)<=threshold*Delta
                local=set()
                for i in touches:
                    path=upward[leaves[i]]
                    sites=set(path[:path.index(j)])
                    if threshold==2:
                        assert local.isdisjoint(sites)
                    local.update(sites)
                local.add(j)
                assert used.isdisjoint(local)
                used.update(local)
                seen+=len(touches)
                active=[v for v in active if v not in touches]
                if j and threshold==2:
                    cherries+=1
                if j and threshold>2:
                    protected+=1
            assert not active and seen==len(leaves)
    return protected,cherries


def ladder():
    tested=length=0
    for k in range(1,60):
        delta=F(20,39)-F(1,100*2**k)
        slack=(F(20,13)-3*delta)/5
        d=delta+slack
        assert delta+d<F(40,39)
        while d>=F(1,2):
            rho=delta+d
            b=1-1/rho+slack/100
            a=(F(1,2)-20*b)/13-slack/100
            assert b<F(1,40) and a>0 and 13*a+20*b<F(1,2)
            new=2*rho-F(20,13)+slack
            assert rho*(F(1,2)-a)<new<d
            d=new
            length+=1
        tested+=1
    return tested,length


def flow():
    # Exact gate-clock accounting on a small source set with a common
    # marginal price and paths of distinct true costs.
    ntests=0
    for k in range(1,9):
        for j in range(1,k+1):
            H=j+2
            rows=[]
            for i in range(1,k+1):
                starts=[0]
                finishes=[]
                for t in range(1,i+3):
                    d=1+(max(0,H-i-2) if t==2 else 0)
                    finishes.append(starts[-1]+d)
                    starts.append(finishes[-1])
                rows.extend(zip(starts,finishes))
            M=sum(i+2 for i in range(1,j+1))
            lost=0
            for t in range(H):
                old=sum(b<=t for a,b in rows)
                active=sum(a<=t<b for a,b in rows)
                moved=sum(b==t+1 for a,b in rows)
                assert old+active>=k and moved<=active
                lost+=active-moved
            assert lost==j*H-M
            ntests+=1
    return ntests


if __name__=="__main__":
    print("private and external prefix placements",*prefixes())
    print("removed trees and disjoint branching groups",*groups())
    print("schedules and strict iteration steps",*ladder())
    print("gate schedules",flow())
