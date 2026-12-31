"""Numerical checks on complementary images and band sums; no graph inference."""
from itertools import product
from random import Random
from math import gcd
assert __debug__
rng=Random(700)


def comp():
    cnt=0
    for p in (4,8,16,32):
        for q in (4,8,16,32):
            for a in range(1,p):
                for b in range(1,q):
                    A=(a,p-a);B=(b,q-b)
                    for u,v in product(A,B):
                        for d in (u-v,v-u,128-u-v):
                            if d<=0:continue
                            aplus,aminus,bplus,bminus=u,128-u,d+v,d+128-v
                            if aplus==bplus:assert (p-u)+v+d==p
                            if aminus==bminus:assert u+(q-v)+d==q
                            if aminus==bplus:assert u+v+d==128
                            cnt+=1
    print("indexed pairs of complementary arrivals",cnt)


def intervals():
    for _ in range(500):
        g=rng.randrange(7,10000);q=g//gcd(2,g)
        L=[rng.randrange(1,10) for _ in range(rng.randrange(2,10))]
        L[0]=rng.choice([1,2])
        T=max(3,max(L)+1)
        r=rng.choice([1,2])
        sets=[(v,v+q*rng.randrange(0,5)) for v in L]
        ss={(sum(s)+r)%q for s in product(*sets)}
        assert len(ss)==1
        assert next(iter(ss)) in {i%q for i in range(1,5+(len(L)-1)*(T-1))}
    print("band residue samples",500)


def crossing():
    # Equal-length paths do not automatically allow a tail exchange.
    A=(0,1,2,3,4)
    B=(0,3,2,1,4)
    t=A.index(1);s=B.index(1)
    nonroute=B[:s]+A[t:]
    assert len(set(nonroute))<len(nonroute)
    print("reversed common order negative control OK")


if __name__=="__main__":comp();intervals();crossing()
