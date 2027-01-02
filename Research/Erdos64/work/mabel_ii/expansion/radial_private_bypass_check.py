"""Finite geometry checks for a minimum Q bypass and marked geodesic repair."""
from collections import Counter
from itertools import combinations
import random

import networkx as nx

C=Counter()
randomizer=random.Random(9172)


def add_path(seq,extra):
    if seq:
        assert seq[-1]==extra[0]
        seq.extend(extra[1:])
    else:
        seq.extend(extra)


def network(n):
    T=nx.wheel_graph(n)
    # The sparse rim cases require longer route covers.
    for u,v in combinations(range(1,n),2):
        if randomizer.random()<.08:
            T.add_edge(u,v)
    X=nx.Graph()
    lifts={}
    for j,(u,v) in enumerate(T.edges):
        c=randomizer.randrange(1,10)
        sites=[u]+[(j,h) for h in range(1,c)]+[v]
        nx.add_path(X,sites)
        T[u][v]["weight"]=c
        lifts[u,v]=sites
        lifts[v,u]=sites[::-1]
    return T,X,lifts


def expand(path,lifts):
    result=[]
    for u,v in zip(path,path[1:]):
        add_path(result,lifts[u,v])
    return result


def cover(T,b,x,y,X,lifts):
    H=T.copy()
    H.remove_node(b)
    Q=nx.shortest_path(H,x,y,weight="weight")
    M=len(Q)-2
    if M<1:return
    robust=nx.path_graph(Q)
    opts=[]
    for i,j in combinations(range(len(Q)),2):
        if j==i+1: continue
        A=H.copy()
        A.remove_nodes_from(set(Q)-{Q[i],Q[j]})
        if not nx.has_path(A,Q[i],Q[j]):continue
        path=nx.shortest_path(A,Q[i],Q[j],weight="weight")
        mask=sum(1<<(h-1) for h in range(i+1,j))
        opts.append((mask,path,expand(path,lifts)))
    dp={0:(0,[])}
    for r,(mask,_,lift) in enumerate(opts):
        for z,(p,chosen) in list(dp.items()):
            L=p+len(lift)-1
            t=mask|z
            if t not in dp or dp[t][0]>L: dp[t]=(L,chosen+[r])
    total,indices=dp[(1<<M)-1]
    assert len(indices)<=M
    C["optimal covers"]+=1
    family=[opts[r] for r in indices]
    K=X.copy()
    K.remove_nodes_from(Q+[b])
    samples=[]
    for i,(mask,path,lift) in enumerate(family):
        nx.add_path(robust,path)
        if len(lift)>2:
            assert nx.shortest_path_length(K,lift[1],lift[-2])==len(lift)-3
        cost=len(lift)-1
        mids=[v for j,v in enumerate(lift) if cost<=3*j<=2*cost]
        samples.append((cost,mids))
    for i in Q[1:-1]:
        B=robust.copy()
        B.remove_node(i)
        assert nx.has_path(B,x,y)
        C["surviving covered requests"]+=1
    for (a,A),(c,B) in combinations(samples,2):
        for x in A:
            lengths=nx.single_source_shortest_path_length(K,x)
            for y in B:
                assert 3*lengths.get(y,10**6)>=a+c
                C["middle distance inequalities"]+=1
                if y in lengths:C["connected middle pairs"]+=1


def chains():
    for k in range(4,13):
        X=nx.path_graph(k)
        mids=[]
        for i in range(1,k-1):
            ear=[i-1]+[("e",i,j) for j in range(7)]+[i+1]
            nx.add_path(X,ear)
            mids.append(ear[4])
        for i,(u,v) in enumerate(zip(mids,mids[1:])):
            nx.add_path(X,[u]+[("c",i,j) for j in range(10)]+[v])
        assert nx.is_biconnected(X)
        b=-1
        X.add_edges_from((b,v) for v in list(X))
        paths={(u,v):[u,v] for u in X for v in X[u]}
        cover(X,b,0,k-1,X,paths)


def marked_windows():
    for n in range(5,80):
        P=list(range(n))
        T=nx.path_graph(P)
        terms=[i for i in range(1,n-1) if randomizer.randrange(3)==0]
        path=[0]
        for j in range(1,n):
            if j in terms:
                v=("x",j)
                T.add_edge(j-1,v)
                T.add_edge(j,v)
                path.append(v)
            path.append(j)
        assert nx.is_simple_path(T,path)
        assert nx.shortest_path_length(T,0,n-1)==n-1
        assert len(path)-n==len(terms)
        C["independent geodesic window substitutions"]+=len(terms)


def exponents():
    for q in range(201,501):
        t=q/(2*q-100)
        chi=q*t/100
        beta=1-100/q
        assert .5<t<1
        assert abs(chi-1/(1-beta**2))<1e-12
        assert abs(q/100-(q/100-1)*t-chi)<1e-12
        C["balanced exponent identities"]+=1


if __name__=="__main__":
    for n in range(6,18):
        for _ in range(30):
            T,X,lifts=network(n)
            b=0 if randomizer.randrange(2) else randomizer.randrange(n)
            x,y=randomizer.sample(sorted(set(T)-{b}),2)
            cover(T,b,x,y,X,lifts)
    chains()
    marked_windows()
    exponents()
    for name in sorted(C):print(name,C[name])
    print("All checks passed")
