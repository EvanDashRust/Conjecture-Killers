"""Arithmetic of the same coefficients under repeated selection and renewed activation."""
from collections import Counter
from fractions import Fraction as F
import random

stat=Counter()
rng=random.Random(805)


def check(de,a):
    gamma=(2*a-1)/2
    rho=1-gamma
    t=(a-gamma)/rho
    mu=(1+t+ t)/4
    nu=(mu+F(1,2))/2
    eps=gamma/2
    omega=rho*(t-mu)
    alpha=de*(a-F(1,2))/10
    r=F(1,2)-alpha
    h=F(1,2)+2*alpha
    xi=min(omega,mu-nu,mu)/3
    q=1+1/(1-de)
    assert F(1,2)<nu<mu<t<a and rho*t==a-gamma
    assert xi>0 and (mu+omega)/2>xi
    assert 1-a+(1-mu)*eps < 1-mu-omega
    assert 1-t*rho-mu*gamma == 1-mu-omega
    lower=r-(h-r)*(1-de)/de
    assert lower>max(1-a,F(46,100))
    assert r>max(1-a,1/q)
    assert h<=F(505,1000) and r>=F(4975,10000)
    assert h-F(46,100)+F(1,3)<r
    assert max(1-a-F(43,100),F(57,100)/q)<F(1,3)
    assert 2*h-2*(1-mu)==2*mu-1+4*alpha>0
    stat["reset and activation tuples"]+=1


def bands():
    # Model a forest of surviving private choices. Child fractions need
    # only be bounded by a quarter. Explicitly charge disjoint leaves.
    for _ in range(300):
        n=rng.randint(60,6000)
        stack=[(list(range(n)),0)]
        costs={}
        while stack:
            sites,level=stack.pop()
            m=len(sites)
            if not m:
                continue
            j=m.bit_length()
            assert not costs.get(j,set()).intersection(sites)
            costs.setdefault(j,set()).update(sites)
            stat["incomparable node counts"]+=1
            if m<16:
                continue
            count=rng.randint(4,8)
            step=m//count
            offset=0
            for i in range(count):
                length=rng.randint(max(1,step//2),step)
                assert 4*length<=m
                stack.append((sites[offset:offset+length],level+1))
                offset+=length
        assert all(len(s)<=n for s in costs.values())
        stat["root bands"]+=len(costs)


if __name__=="__main__":
    assert __debug__
    for k in range(1,500):
        delta=F(k,2000)
        for a in (F(3,5), F(1,2)+delta/5, 1-1/(2+(delta/4)**2/800000)):
            check(delta,a)
    bands()
    for key,v in sorted(stat.items()):
        print(key,v)
    print("PASS. Finite rate and antichain controls. No threshold computation.")
