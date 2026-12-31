"""Finite control of sparse tile reserves in apex_tiles §7–8; assertions required."""
from random import Random
from math import log2
from collections import Counter

assert __debug__
rnd=Random(669)
tot=0
for exp in range(4,21):
    H=1<<exp
    for R in (32,64,128,256):
        for _ in range(32):
            a,b=exp-1,2*exp
            t={j:1<<(2*exp-j) for j in range(a,b+1)}
            size={j:rnd.randint(0,R*t[j]-1) for j in t}
            i=rnd.randrange(a,b+1)
            size[i]+=R*t[i]+rnd.randint(0,10**5)*R*H
            assert sum(t.values())<=4*H
            i=max(j for j in size if size[j]>=R*t[j])
            assert sum(size[j] for j in size if j>i)<4*R*H
            B=1<<i
            k=R*t[i]
            assert k<=size[i]
            # m in [B,2B), normalized width in [m/2,m]
            spread=k*B//2
            assert spread>=R*H*H//2
            assert R*H*H*2>=2*k*B
            # model cardinality min kappa m^2/H^2 for kappa=1/4
            K=k*B*B//(4*H*H)
            assert 4*K>=R*B
            if R>=256:
                loss=12*(2*B)*2*k*B//K
                assert loss<=192*H*H
            tot+=1
print("dyadic reserve and omitted classes",tot)

# Shrink the parameters so full sumsets can be formed directly.
def make_sum(menus):
    S=1
    for M in menus:
        T=0
        for m in M:
            T|=S<<m
        S=T
    return S
seeds=0
for h in range(4,17):
    for B in range(h,min(3*h+1,h*h)):
        R=9
        used=(R*h*h+B-1)//B
        menus=[]
        for i in range(used):
            s=2*B-1-rnd.randrange(B)
            M={0,1,s}
            while len(M)<s*s/(4*h*h)+1:
                M.add(rnd.randrange(s+1))
            menus.append(M)
        S=make_sum(menus)
        length=sum(max(M) for M in menus)
        start=length//4
        assert length>=R*h*h
        assert (S>>start)&((1<<(length-2*start))-1)==(1<<(length-2*start))-1
        # Add lower menus by endpoint overlap, including multiples of a chosen gcd.
        lo,hi=start,length-start-1
        for _ in range(6):
            m=rnd.randint(1,B)
            S|=S<<m
            hi+=m
            assert (S>>lo)&((1<<(hi-lo+1))-1)==(1<<(hi-lo+1))-1
        seeds+=1
print("exact small menu and extension controls",seeds)

# Physical scales as powers of two, including the case of a bounded number of deletions.
cases=0
for j in range(12,80):
    d=1<<(12*j)
    for r in range(j,3*j+1):
        n=d<<r
        q=1<<(12*j-4*r)
        H=1<<(r+r//3)
        J=H*H<<(r//2)
        assert n<d*H
        assert H*H<J
        assert q*J<d
        assert q*n*n<d**3
        assert q*int(log2(H))*H<d
        cases+=1
print("separated spatial, tile and deletion scales",cases)
print("OK; bounds sampled for arithmetic only")
