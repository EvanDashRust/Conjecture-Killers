"""Finite packing tests used by the capped contact argument in puncture_rigid.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import ceil
from random import Random
import networkx as nx

rng=Random(640046)
cnt=Counter()


def weave():
    for perm in permutations(range(7)):
        best=[]
        for sign in (-1,1):
            b=[]
            for i,v in enumerate(perm):
                b.append(max((s+[i] for s in b if sign*(perm[s[-1]]-v)<0),
                             default=[i],key=len))
            best=max([best]+b,key=len)
        assert len(best)>=3
        a=[(0,i) for i in range(7)]
        b=[(1,i) for i in range(7)]
        G=nx.Graph()
        nx.add_path(G,a)
        nx.add_path(G,b)
        P=[]
        for k,i in enumerate(best):
            ear=[a[i],(2,i),b[perm[i]]]
            nx.add_path(G,ear)
            if k%2:
                ear.reverse()
            if P:
                x,y=P[-1],ear[0]
                assert x[0]==y[0]
                sign=1 if x[1]<y[1] else -1
                P.extend((x[0],t) for t in range(x[1]+sign,y[1],sign))
            P+=ear
        assert len(set(P))==len(P) and nx.is_simple_path(G,P)
        assert sum(x[0]==2 for x in P)==len(best)
        cnt['weaves']+=1


def bins():
    for _ in range(300):
        j=rng.randint(2,18)
        G=nx.Graph()
        for i in range(j):
            nx.add_path(G,[(i,t) for t in range(20)])
        H=nx.gnp_random_graph(j,0.5,seed=rng)
        Q=nx.dfs_tree(H,rng.randrange(j))
        v=max(Q,key=lambda x:nx.shortest_path_length(Q,next(iter(Q)),x))
        Q=nx.shortest_path(Q,next(iter(Q)),v)
        if len(Q)<2:
            continue
        P=[]
        for a,b in zip(Q,Q[1:]):
            t=rng.randrange(20)
            while P and P[-1][1]==t:
                t=rng.randrange(20)
            if P:
                u=P[-1][1]
                step=1 if t>u else -1
                P.extend((a,x) for x in range(u+step,t,step))
            ear=[(a,t),(-1,a),(b,rng.randrange(20))]
            nx.add_path(G,ear)
            P+=ear
        assert nx.is_simple_path(G,P)
        cnt['paths across different rails']+=1

def exponents():
    for a in [F(1,x) for x in range(1,61)]:
        s=ceil(16/a)
        assert s*F(1,8)>1/a
        for rho in [F(1,i) for i in range(3,23)]:
            d=rho/(2*s)
            assert 1-rho>F(1,8)+d
            assert 1-rho+s*d==1-rho/2
            assert d/2<rho/8
            cnt['power separations']+=1


def cleanup():
    for _ in range(600):
        n=rng.randint(30,5000)
        # Model the two resource bounds by placing payments outside a
        # largest child, with a new depth only on moving to a smaller child.
        invoices=Counter()
        r=rng.randint(3,15)
        def cut(v,depth):
            if v<3*r:
                return
            a=rng.randint(r,v//2)
            invoices[depth]+=a//r
            cut(v-a,depth)
            cut(a,depth+1)
        cut(n,0)
        assert all(v*r<=n for v in invoices.values())
        assert sum(invoices.values())*r<=n*n.bit_length()
        cnt['repeated branch payments']+=len(invoices)


if __name__=='__main__':
    weave()
    bins()
    exponents()
    cleanup()
    for k,v in sorted(cnt.items()):
        print(k,v)
