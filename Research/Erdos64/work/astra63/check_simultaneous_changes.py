"""Translation boundaries, finite generation and scale checks."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from random import Random
C=Counter()
rng=Random(283011)


def rot(m,d,h):
    return ((m<<h)|(m>>(d-h)))&((1<<d)-1)


def add(m,d,A):
    y=0
    for a in A:
        y|=rot(m,d,a)
    return y


def audit(m,d,H,s=1,t=20):
    b=min(m.bit_count(),d-m.bit_count())
    assert b>0
    cost=[(rot(m,d,a)&~m).bit_count() for a in range(d)]
    A=[a for a in range(d) if cost[a]*t<=b*s]
    e=gcd(d,*A)
    assert 0 in A and all((-a)%d in A for a in A)
    for step in range(1,H+2):
        if d%step:
            continue
        assert sum(cost[::step])*4*step>=b*d
        C["subgroup averages"]+=1
    if e>H+1:
        C["exact"]+=1
        return
    C["sparse"]+=1
    R=t//(8*s)
    S=1
    for j in range(1,R+1):
        S=add(S,d,A)
        assert S.bit_count()*R<=3*j*d
    assert S.bit_count()<d//e
    if len(A)>1 and R>=8:
        C["nontrivial sparse"]+=1


for d in range(2,15):
    for m in range(1,(1<<d)-1):
        # Find the shortest cyclic run after opening at a missing position.
        mask=m
        while mask&1:
            mask=rot(mask,d,1)
        H=min(len(x) for x in bin(mask)[2:].split("0") if x)-1
        audit(m,d,H)
        C["all small unions"]+=1
for _ in range(550):
    d=rng.randrange(250,2500)
    H=rng.randrange(33)
    m=(1<<rng.randrange(d//3,d//2))-1
    t=rng.randint(66,95)
    audit(m,d,H,1,t)
    for step in range(22):
        b=min(m.bit_count(),d-m.bit_count())
        a=rng.randrange(d)
        z=m|rot(m,d,a)
        if z.bit_count()==d:
            break
        if t*(z.bit_count()-m.bit_count())>b:
            if m.bit_count()<=d/2:
                assert z.bit_count()*t>m.bit_count()*(t+1)
            else:
                assert (d-z.bit_count())*t<(d-m.bit_count())*(t-1)
            m=z
            C["greedy steps"]+=1
    audit(m,d,H,1,t)

for i in range(1,501):
    b=F(i,20000)
    xi=b/5000
    J=b/40
    assert J+(1-4*b)<1-3*b
    assert J+b/20<b/8
    assert b/8+1-5*b+8*xi<1-xi
    assert J+1-b/20<1-b/50<1-18*xi
    assert b/50<J
    C["budgets"]+=1
for name,value in sorted(C.items()):
    print(name,value)
