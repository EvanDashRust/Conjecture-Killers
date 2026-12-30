"""Finite checks for extra_tip_projection.md. No dependencies beyond Python."""
from itertools import permutations, combinations
from math import gcd, isqrt
from random import Random

def cyc(x,y,r):
    return {(x+j)%r for j in range((y-x)%r+1)}

def geometry():
    first=middle=last=0
    r=19
    for x,y,a in permutations(range(r),3):
        if x>=y:
            continue
        assert (y not in cyc(a,x,r)) ^ (y not in cyc(x,a,r))
        first += 1
        if a<x:
            assert y not in range(a,x+1)
            last += 1
    for T in range(5,13):
        for a,b in combinations(range(30),2):
            if 4*(b-a)>=T:
                continue
            for x in range(a+T,30):
                for y in range(b+T,30):
                    if x==y:
                        continue
                    assert all(p not in range(a,b+1) for p in (x,y))
                    middle+=1
    return first,middle,last

def correction():
    rng=Random(184973)
    total=0
    for w in range(2,69):
        u=w
        while (u&1)==0:
            u//=2
        for p in range(3,180):
            if gcd(p,u)!=1:
                continue
            l=rng.randrange(1,p-1)
            jump=rng.randrange(5,119)
            y0=rng.randrange(4*w)
            x=y0-jump+rng.randrange(140,151)*w
            assert x>y0 and (x+jump-y0)%w==0
            assert (x-y0+l)%w==(l-jump)%w
            for start in range(u):
                assert any((start+2*p*j-1)%u==0 for j in range(u))
                total+=1
    return total

def different_powers():
    allocated=0
    for k in range(8,20):
        q=1<<k
        B=4*q
        T=isqrt(B)
        S=3*((isqrt(B-1)+1+2)//3)
        assert S>=T and S<=B**.9996
        m=B//12
        x=[start+j for start in range(0,B-2*S+1,2*S) for j in range(0,S,3)][:m]
        assert len(x)==m
        occupied={v for u in x for v in (u,u+S)}
        assert len(occupied)==2*m and max(occupied)<B
        assert all(a%3==0 for a in occupied)
        assert ((q-3)+(2*q-3))%3==0 and q-3>0
        assert 3*q<=B
        allocated+=m
    return allocated

if __name__=="__main__":
    print("arc, cluster, earlier-list controls:",geometry())
    print("odd-part adjustments:",correction())
    print("per-bin slots in unequal-power controls:",different_powers())
