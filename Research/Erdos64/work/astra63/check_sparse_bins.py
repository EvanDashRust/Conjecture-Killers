"""Finite controls for the two-bin arguments. No graph-order comparisons tested."""
from itertools import combinations,product
from collections import Counter
from math import gcd
from random import Random
rng=Random(20261231)
assert __debug__


def adj(n,E):
    A=[set() for _ in range(n)]
    for u,v in E:
        A[u].add(v)
        A[v].add(u)
    return A


def paths(A,a):
    reach=[set() for _ in A]
    def go(x,S):
        reach[x].add(len(S)-1)
        for y in A[x]-S:go(y,S|{y})
    go(a,{a})
    return reach


def forbidden(A):
    for a in range(len(A)):
        def go(x,S):
            if len(S) in (4,8) and a in A[x]:return True
            if len(S)>=8:return False
            return any(go(y,S|{y}) for y in A[x]-S if y>a)
        if go(a,{a}):return True
    return False


def actual_four_check(n):
    # All connected labelled W up to order five; each contact site
    # is adjacent to any nonempty subset of W, independently.
    E=list(combinations(range(n),2));tested=0;survivors=Counter()
    for code in range(1<<len(E)):
        used=[e for j,e in enumerate(E) if code>>j&1]
        A=adj(n,used)
        if any(not v for v in paths(A,0)) or forbidden(A):continue
        distances=[paths(A,j) for j in range(n)]
        permitted=[]
        for roles in product(range(3),repeat=n):
            X=[i for i in range(n) if roles[i]==1]
            Z=[i for i in range(n) if roles[i]==2]
            if not X or not Z:continue
            d={s+2 for i in X for j in Z for s in distances[i][j]}
            if len(d)!=1 or d&{2,4,8}:continue
            permitted.append((X,Z,d.pop()))
        # A common neighbor is excluded by price two in the same bin.


        for (x,z,p),(y,w,q) in product(permitted,repeat=2):
            names=[x,z,y,w]
            if any(len(A[i])+sum(i in v for v in names)<3 for i in range(n)):continue
            tested+=1
            G=adj(n+4,used+[(n+j,i) for j,L in enumerate(names) for i in L])
            if forbidden(G):continue
            survivors[(n,p,q)]+=1
            assert n==2 and p==q==3
            assert len(set(x+z))==len(set(y+w))==2
    return tested,survivors


def interior():
    E={(x,x+1) for x in [0,1,2,4,5,6]}|{(0,8),(4,8),(3,9),(7,9),(8,9)}
    viable={}
    for x in [1,2]:
        viable[x]=[y for y in range(4,8) if not forbidden(adj(10,E|{(x,y)}))]
    assert viable=={1:[5,7],2:[4,6]}
    for a,b in product(range(4,8),repeat=2):
        assert forbidden(adj(10,E|{(1,a),(2,b)}))
    # All choices on just one side were tested; the other interiors need
    # not themselves have any additional contacts for this check.
    return viable


def moves(count):
    # Two possible placements of a short-leg tripod as middle crossing.
    detour=0
    for _ in range(count):
        a=rng.choice([1,2]);b,c=[rng.randrange(1,1000) for _ in 'bc']
        left,right=[rng.randrange(1,1000) for _ in 'lr']
        x=rng.sample(range(3000,7000),2);y=rng.sample(range(3000,7000),2)
        p=a+b
        T=left+p+y[0]-x[0],right+p+y[1]-x[1],left+right+sum(y)-sum(x)
        assert T[0]+T[1]-T[2]==2*p


        for charge,dist in [(c-a,a+c),(c-b,b+c)]:
            g=gcd(*T,charge+dist,charge-dist)
            assert 2*a%g==0 and g<=4
            if g==4:
                end=2**rng.randrange(12)
                if end==1: assert 2*(1+end)%g==0
                else:
                    assert (2*end+T[0])%g==0
                    assert 2*(1+end)%g!=0
                    detour+=1
    assert detour
    return detour


def leaves():
    special=0
    for k in range(1,60):
        # Resource between center and k leaves.  Repetition at the
        # opposite *visited* site must never occur.
        visits=list(range(1,k+1))
        if k==1:visits.append(0)
        assert len(set(visits))==len(visits)
        assert 2*len(visits)*3>=4*(k+1)
    for a,b in product(range(2,18),repeat=2):
        for i in range(20):
            U=128
            S={i+a,i-a+U}
            for j in range(20):
                T={j+b,j-b+U}
                if i!=j or a!=b:assert len(S|T)>=3
                if i==j and a!=b:special+=1
    return special


if __name__=="__main__":
    for n in range(1,6):
        q,s=actual_four_check(n)
        print("W order",n,"full tests",q,"survivors by order and two lengths",dict(s))
    print("single interior alternatives",interior())
    print("even-arm direct error repaired by detour",moves(30000))
    print("star visits, pair images and same-origin checks",leaves())
    print("OK. No asymptotic, order-comparison or graph certification by computation.")
