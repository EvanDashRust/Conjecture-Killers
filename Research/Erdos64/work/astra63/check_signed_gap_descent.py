"""Finite bounds for signed_gap_descent.md, including the packet charges."""
from fractions import Fraction as F
from collections import Counter
from random import Random

rnd=Random(6464)
stats=Counter()
for trial in range(30000):
    k=rnd.randint(1,40)
    u=rnd.randint(0,k+5)
    j=max(1,u-k)+rnd.randrange(13)
    lo=hi=u
    deficit=loss=gift=0
    for _ in range(k):
        d=rnd.randint(1,80)
        b=4*d+rnd.randint(3,12)
        kind=rnd.randrange(3)
        if kind==0:
            l,u1=d,b
            gift+=b
        elif kind==1:
            l=rnd.randint(d,b)
            u1=rnd.randint(l,b)
            loss+=l-d+b-u1
        else:
            l=rnd.randint(d,b)
            u1=rnd.randint(l,b)
            deficit+=max(0,1+2*l-u1)
        lo+=l;hi+=u1
    assert 2*lo-hi<=j+deficit+3*loss-F(gift,4)
    stats['charged packet inequalities']+=1

for t in range(10,55):
    P=2**t
    K=F(102,100)*P
    for g in [F(1),F(1,2),F(1,100),F(1,10**7)]:
        R=g*P/1000
        if R<1:continue
        for D in [2*P,4*P,8*P,2**(t+30)]:
            cut=D-K-2*R
            assert D-R-cut-R>=K
            assert 4*R/g<cut
            assert 3*cut>D+2*R
            assert K/2+2*R/g+R+1<K
            if 2*cut<D+2*R:
                assert D==2*P
                assert cut>=F(978,1000)*P
                assert 2*P+R/2-F(978,1000)*P+K/2+1<2*P
                assert 2*P-2*cut+2*R-1<F(46,1000)*P
                assert R+2*R/g+2*(F(46,1000)*P+1)<K
            stats['threshold ledgers']+=1

for R in range(2,60):
    for d in range(1,80):
        p=4*R*(d+1)
        assert p-R*d-(R-1)>=3*F(p,4)
        stats['donor pressure after bare corrections']+=1
for k,v in sorted(stats.items()):print(k,v)
