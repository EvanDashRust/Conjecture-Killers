"""Local controls, not a proof of asymptotic claims."""
from itertools import product, permutations, combinations
from random import Random
from collections import defaultdict
from math import gcd
rng=Random(686)
assert __debug__


def price_menu():
    prices=[]
    for _ in range(3):
        v=rng.choice([1,2,rng.randrange(3,1000)])
        prices.append([v] if v<=2 else [v,v+rng.choice([1,2])])
    a,b=rng.randrange(2,1000),rng.randrange(2,1000)
    S=set()
    for p,q,r in product(*prices):
        h,j,k=a-p-q,b-q-r,a+b-p-r
        assert k-h-j==2*q
        S.update([h,j,k])
    assert min(S)*2<=max(S)
    return S


def price_checks():
    mixed=0
    for _ in range(30000):
        S=price_menu()
        R=price_menu()
        if rng.randrange(8)==0:
            # Negative control on a possible nonconstancy shortcut.
            S={-4}
        M=max(map(abs,S|R))
        W={a+b for a in S for b in R}
        assert 4*max(map(abs,W))>=M
        assert 1<=gcd(*W)<=8
        mixed+=min(W)<0<max(W)
    print("signed pairs",30000,"mixed signs",mixed)


def cover():
    cases=0
    meet=lambda A,B:A[0]<=B[1] and B[0]<=A[1]
    for _ in range(5000):
        F=[]
        for j in range(30):
            X,Y=[tuple(sorted(rng.sample(range(20),2))) for k in range(2)]
            if all(meet(X,U) or meet(Y,V) for U,V in F):F.append((X,Y))
        for x in range(20):
            A=[Y for X,Y in F if X[1]<=x]
            if any(not meet(y,w) for y,w in combinations(A,2)):
                for z in ([Y for X,Y in F if X[1]<x],[Y for X,Y in F if X[0]>x]):
                    assert not z or max(y[0] for y in z)<=min(y[1] for y in z)
                break
        else: assert max(Y[0] for X,Y in F)<=min(Y[1] for X,Y in F)
        cases+=1
    print("three cuts for two-axis families",cases)


def pairing_check():
    def trace(y):
        adj=defaultdict(list)
        def edge(a,b):
            adj[a].append(b);adj[b].append(a)
        edge(1,2);edge(5,6)
        for i,j in enumerate(y):edge(i,j+4)
        def end(a):
            b=adj[a][0]
            while len(adj[b])==2:
                prev=a
                a,b=b,next(k for k in adj[b] if k!=prev)
            return b
        return end(0)==3 and end(4)==7
    assert trace([1,0,3,2]) and trace([2,3,0,1])
    assert not trace([0,1,2,3])
    print("two forward swaps retain the two prescribed pairs")


def occupation():
    count=0
    for n in range(2,9):
        for y in permutations(range(n)):
            if any(abs(a-b)==1 for a,b in zip(y,y[1:])):continue
            x=[0]*n
            for i,j in enumerate(y):x[j]=i
            var=sum(abs(a-b) for a,b in zip(x,x[1:]))
            vx=max(sum(min(a,b)<=q<max(a,b) for a,b in zip(x,x[1:])) for q in range(n-1))
            vy=max(sum(min(a,b)<=q<max(a,b) for a,b in zip(y,y[1:])) for q in range(n-1))
            assert var<=vx*(n-1)
            # Threshold K for both coordinate gaps at each pair of a star.
            for K in range(2,n+2):
                bad=False
                for i,j in enumerate(y):
                    signs={(i-u)*(j-v)>0 for u,v in enumerate(y) if i!=u and
                           max(abs(i-u),abs(j-v))<K}
                    if len(signs)>1:
                        bad=True;break
                if bad:continue
                for u,v in zip(y,y[1:]):
                    assert any(abs(x[p]-x[p+1])>=K for p in range(min(u,v),max(u,v)))
                assert K<=vx*vy
                count+=1
    print("square-free bijections without a short star, thresholds",count)


def anchors():
    count=0
    for n in range(2,9):
        for y in permutations(range(n)):
            V=[]
            for i,j in enumerate(y):
                s={(i-u)*(j-v)>0 for u,v in enumerate(y) if i!=u}
                if len(s)==1:V.append(i)
            for a,b in zip(V,V[1:]):
                assert abs(y[a]-y[b])==b-a
                assert max(y[a:b+1])-min(y[a:b+1])==b-a
                count+=1
    print("inter-anchor intervals",count)


def powers():
    for e in [1e-8,1e-20]:
        assert 1-1/100000+1/1e6+e < 1-e*1e-5
    assert 8*(10**8)**2<10**30//1000
    assert 97/4>8
    print("guard and constant checks")


if __name__=="__main__":
    price_checks();cover();pairing_check();occupation();anchors();powers()
    print("OK. No finite test of the comparison, spacing theorem, or full coverage.")
