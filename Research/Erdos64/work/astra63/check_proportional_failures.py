"""Integer arithmetic only. No generated menu is assumed to be a real raw."""
from random import Random
from itertools import combinations
rng=Random(622)

def merit(B,m=20):
    # eta=1/m, multiplied by m
    start=last=-9
    best=-10**9
    for b in sorted(B):
        if b!=last+1:start=b
        best=max(best,m*b-(2*m-1)*start)
        last=b
    return best

def sumset(A,B):return {a+b for a in A for b in B}
def check(count,m):
    selected=hits=0
    for _ in range(count):
        k=rng.randrange(1,10)
        u=rng.randrange(k+4)
        raw=[]
        for i in range(k):
            e=rng.randrange(1,45)
            q=2*e+rng.randrange(3,30)
            x=rng.randrange(e,q)
            raw.append({e,q,x,x+1}|set(rng.sample(range(e,q),3)))
        charge=[]
        F=0
        cap={u}
        for A in raw:
            e=min(A);f=merit(A,m);F+=f
            fail=f<m-e-1
            if fail:
                assert merit(A,1_000_000)<1_000_000
                selected+=1
            charge.append((e+1)*fail)
            cap=sumset(cap,A)
        d=min(cap);G=merit(cap,m)
        assert G>=F-(m-1)*u
        assert G>=-d-m*sum(charge)-3*(m-1)
        assert 2*max(sum(charge[0::2]),sum(charge[1::2]))>=sum(charge)
        if G<=-3*d:
            assert m*sum(charge)>=2*d-3*(m-1)
            hits+=1
    return count,selected,hits
for m in (8,20,50):
    print(m,"systems, charged terms, negative tests:",check(1600,m))
print("PASS interval and parity charges only")
