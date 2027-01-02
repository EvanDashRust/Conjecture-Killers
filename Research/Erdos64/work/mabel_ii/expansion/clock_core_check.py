"""Checks for clock_core.md. The degree tail is measured on actual vertices."""
from fractions import Fraction as F
from random import Random
from collections import Counter
from math import gcd
import networkx as nx

rng=Random(640043)
counts=Counter()


def records():
    for rep in range(650):
        j=rng.randint(3,13)
        L=rng.randint(7,15)
        # x is the incoming mass. Active includes directed moves in both orders.
        x=[F(rng.randint(0,20),20) for _ in range(j)]
        y=x.copy()
        length=[rng.randint(2,L) for _ in x]
        rec=[]
        for i in range(j):
            for k in range(i,j):
                if i==k or rng.randrange(4)==0:
                    if i!=k:
                        rec.append((abs(x[i]-x[k]),i,k,False))
                    if rng.randrange(4)==0:
                        rec.append((min(x[i],x[k]),i,k,True))
                    if rng.randrange(4)==0:
                        rec.append((min(x[i],x[k]),k,i,True))
        picked={}
        matching=[]
        resp={}
        for e in sorted(rec,reverse=True):
            w,i,k,active=e
            if i not in picked and k not in picked:
                picked[i]=picked[k]=e
                matching.append(e)
                if active:
                    y[k]-=w
                else:
                    y[i]=(3*x[i]+x[k])/4
                    y[k]=(3*x[k]+x[i])/4
            resp[e]=max(picked[v] for v in (i,k) if v in picked)
            assert resp[e][0]>=w
        assert sum(s*s-t*t for s,t in zip(x,y))>=F(3,8)*sum(e[0]**2 for e in matching)
        assert all(0<=q<=1 for q in y)
        csum=0
        weighted=0
        for t in range(1,21):
            big={i for i in range(j) if 20*x[i]>=t}
            cover=set()
            for e in rec:
                w,i,k,active=e
                if (i in big and k in big) if active else ((i in big)!=(k in big)):
                    cover.update(resp[e][1:3])
            for w,i,k,active in rec:
                if i in cover or k in cover:
                    continue
                if active:
                    assert not(i in big and k in big)
                else:
                    assert (i in big)==(k in big)
            csum+=len(cover)
            weighted+=sum(length[i] for i in big)
            counts['level tests']+=1
        assert weighted==20*sum(a*b for a,b in zip(x,length))
        assert csum<=200*sum(e[0] for e in matching)


def collars():
    for rep in range(75):
        L=18
        H=L*4
        G=nx.Graph()
        for i in range(3):
            nx.add_path(G,[(i,t) for t in range(H)])
        for k in range(150):
            i,j=rng.sample([0,1,2,3,4],2)
            t=rng.randint(1,H-2)
            G.add_edge((i,t),(j,t+rng.choice([-1,0,1])))
        rail={v for v in G if v[0]<3}
        collar={v for v in rail if not 6<=v[1]%L<L-6}
        Z=G.subgraph(set(G)-collar)
        for a in sorted(rail-collar):
            for b,cost in nx.single_source_shortest_path_length(Z,a,cutoff=3).items():
                assert b[1]//L==a[1]//L
                counts['contained visits']+=1

def exponents():
    assert 6-1-20//2==-5
    assert 26*20<980
    assert F(1,10)-F(9,20)==F(-7,20)
    assert F(1,10)+F(9,20)-F(9,10)==F(-7,20)
    for d in range(2,52):
        vals=[123+d*i for i in (0,3,5)]
        assert gcd(*(a-b for a in vals for b in vals))==d
        counts['different moduli']+=1


if __name__=='__main__':
    records()
    collars()
    exponents()
    for k,v in sorted(counts.items()):
        print(k,v)
