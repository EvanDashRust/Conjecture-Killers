"""Finite controls for three-edge occupation; comparisons remain assumptions."""
from collections import Counter
from itertools import product,combinations,permutations
from math import gcd
from random import Random
rng=Random(693)
assert __debug__


def disjoint_matchings():
    # A family of singleton sites y with two distinct proxy targets apiece.
    # The identity of the pair is unique (actual local turns have price two).
    labels=range(6)
    pairs=list(combinations(labels,2))
    hits=0
    for _ in range(10000):
        X=rng.sample(pairs,rng.randint(1,len(pairs)))
        candidates=[(i,t) for i,(u,v) in enumerate(X) for t in (u,v)]
        rng.shuffle(candidates)
        sx=set();sy=set()
        for i,t in candidates:
            if i not in sx and t not in sy:
                sx.add(i);sy.add(t)
        if len(sx)<=4:
            assert all(set(X[i])<=sy for i in range(len(X)) if i not in sx)
            assert len(X)<=len(sx)+len(sy)*(len(sy)-1)//2<=10
            hits+=1
    return hits


def resource_table():
    T=Counter()
    for a,b,c in product(range(3),repeat=3):
        for x,y,z in product(range(3),repeat=3):
            # x,y,z are origin bin indices; a,b,c the inward neighbors.
            if any(v==w and i!=j for (v,i),(w,j) in combinations([(x,a),(y,b),(z,c)],2)):
                T["local variable"]+=1
                continue
            if x==y==z:
                assert a==b==c
                # All three local prices 2 cannot sum as integer gaps mod >2.
                assert all((2+2-2)%g!=0 for g in range(3,100))
                T["one bin excluded"]+=1
            elif len({x,y,z})==2:
                assert any(v==w and i==j for (v,i),(w,j) in combinations([(x,a),(y,b),(z,c)],2))
                T["two bin proxies"]+=1
            else:
                T["three bins"]+=1
    return dict(T)


def price_test():
    # Independent signed values on the three alternatives; no assumption on sign.
    choices=0
    for i,j in product(range(2,150),repeat=2):
        a,b,c=i-4,j-4,i+j-4
        assert c-a-b==4 and 4%gcd(a,b,c)==0
        choices+=1
    return choices


def burn_in():
    # Arithmetic margins used in the marked order bounds for B.
    for v in (100,200,1000,10000):
        beta=1e-8/v; lamb=10000*beta
        assert beta*(1+1e-8)<lamb/4
        assert 1e-8-.00005 < -1e-9
        assert 2e-8+.1+.5-1 < -1e-9
    for h in range(2,80):
        for x in range(h):
            for y in range(h):
                if x!=y:
                    # A pair e on a private resource can supply projections
                    # e.g. singleton→x, singleton→y. They share a real tip.
                    assert {h,x}&{h,y}=={h}


if __name__=="__main__":
    print("three-edge classifications",resource_table())
    print("bounded proxy tables",disjoint_matchings())
    print("two-step signed checks",price_test())
    burn_in()
    print("OK. No finite coverage or asymptotic comparison certification.")
