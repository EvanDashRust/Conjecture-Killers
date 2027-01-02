"""Regression tests for the nested return rank and marker extension."""
from itertools import combinations
from collections import Counter
import random

import networkx as nx

rng=random.Random(35122)
C=Counter()


def merge(seq,p):
    assert seq[-1]==p[0]
    seq.extend(p[1:])


def interval(seq,v):
    d=1 if seq[-1]<=v else -1
    merge(seq,list(range(seq[-1],v+d,d)))


def rank_weaves():
    for l in range(4,28):
        m=7*l
        for _ in range(16):
            left=sorted(rng.sample(range(1,3*l),l))
            right=sorted(rng.sample(range(4*l,m),l),reverse=True)
            T=nx.path_graph(m+1)
            ears={}
            for i,(a,b) in enumerate(zip(left,right)):
                ears[i]=[a,(i,0),(i,1),b]
                nx.add_path(T,ears[i])
            def rank(x):
                return sum(a<x<b for a,b in zip(left,right))
            for j in range(30):
                x=rng.randrange(2*l)
                y=rng.randrange(2*l,5*l)
                hits=rng.sample(range(l),rng.randrange(0,l//3+1))
                w=[x]+[(i,rng.randrange(2)) for i in hits]+[y]
                A=T.copy()
                nx.add_path(A,w)
                candidates=[i for i in reversed(range(l))
                            if i not in hits and x<left[i]<y<right[i]]
                assert len(candidates)>=rank(y)-rank(x)-len(w)
                if len(candidates)<2:continue
                k=rng.randrange(1,len(candidates)//2+1)
                path=list(range(x+1))
                merge(path,w)
                for q,i in enumerate(candidates[:2*k]):
                    arm=ears[i] if q%2 else list(reversed(ears[i]))
                    interval(path,arm[0])
                    merge(path,arm)
                interval(path,m)
                assert nx.is_simple_path(A,path)
                assert path[0]==0 and path[-1]==m
                assert len(path)-1<=m+len(w)-1+2*k*3
                C["actual nested weaves"]+=1
                if hits:C["weaves after interior hits"]+=1


def arc(P,v,w):
    # P is cyclic with marker between last and first.
    i,j=P.index(v),P.index(w)
    if i>j:return list(reversed(arc(P,w,v)))
    return P[i::-1]+P[:j-1:-1]


def reach():
    for n in range(5,19):
        T=nx.wheel_graph(n)
        for u,v in combinations(range(n),2):
            if rng.random()<.08:T.add_edge(u,v)
        for a,b in T.edges:
            u,v=rng.choice(list(T.edges))
            J=T.copy()
            J.remove_edge(a,b)
            P=nx.shortest_path(J,a,b)
            Q=nx.shortest_path(T,a,u)+[v]
            for x,y in zip(Q,Q[1:]):
                assert x in P
                old=len(P)
                if {x,y}=={a,b}:continue
                if y in P:
                    if abs(P.index(y)-P.index(x))==1:continue
                    X=[x,y]
                else:
                    z=P[(P.index(x)+1)%len(P)]
                    H=nx.subgraph_view(T,filter_node=lambda s:s!=x)
                    way=nx.shortest_path(H,y,z)
                    j=next(j for j,p in enumerate(way) if p in P)
                    X=[x]+way[:j+1]
                Y=arc(P,X[-1],x)
                cycle=X+Y[1:-1]
                assert nx.is_simple_path(T,cycle)
                assert T.has_edge(cycle[0],cycle[-1])
                assert len(cycle)<=old+len(X)-1
                i=cycle.index(a)
                P=cycle[i:]+cycle[:i]
                if P[1]==b:P=[a]+P[:0:-1]
                assert P[0]==a and P[-1]==b
                assert abs(P.index(x)-P.index(y))==1
                C["marker-preserving extensions"]+=1
            assert {u,v}=={a,b} or abs(P.index(u)-P.index(v))==1
            C["individual edge targets"]+=1


if __name__=="__main__":
    reach()
    rank_weaves()
    for key in sorted(C):print(key,C[key])
    print("All checks passed")
