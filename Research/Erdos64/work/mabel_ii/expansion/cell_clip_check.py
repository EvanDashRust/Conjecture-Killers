"""Check clipping, fixed-pair propagation and the heavy/small loss split."""
from random import Random
from collections import Counter
from fractions import Fraction
from itertools import product

rng=Random(649088)
C=Counter()


def overlap():
    for j in range(1,6):
        for H in range(1,8):
            for delta in product(range(H+1),repeat=j):
                old=set(range(H+1))
                for d in delta:
                    old |= {x+d for x in old}
                assert old==set(range(H+sum(delta)+1))
                C['integer two-option overlaps']+=1
    for H in range(1,70):
        left=set(range(H+1))
        assert H+1 not in left|{x+H+2 for x in left}
        C['insufficient seed controls']+=1


def budget():
    for _ in range(350):
        l=rng.randint(100,1000)
        H=max(1,l//50)
        z=[rng.randrange(0,8) for i in range(l)]
        p=[rng.randint(0,5*H) for i in range(l)]
        d=[rng.randrange(0,min(p0,H)//5+1) for p0 in p]
        elig=rng.sample(range(l),rng.randrange((l+1)//2,l+1))
        clipped=[min(p0,H) for p0 in p]
        P=sum(clipped)
        picked=sorted(elig,key=clipped.__getitem__)[:H]
        R=sum(clipped[i] for i in picked)
        assert R*len(elig)<=H*P
        selected=set(picked)
        theta=Fraction(1,10)
        low=high=0
        for i in range(l):
            if i in selected:
                t=rng.randrange(0,clipped[i]+1)
                low+=t
                high+=t+1
            else:
                q=p[i] if p[i]<=H else H
                assert q-2*d[i]>=theta*clipped[i]-2*z[i]
                low+=d[i]
                high+=q
        assert high-2*low>=theta*(P-R)-R-2*sum(z)
        C['clipped bills']+=1
    for k in range(1,20):
        lam=Fraction(k,20)
        theta=Fraction(1,9)
        sigma=theta*lam/101
        assert theta-2*sigma*(theta+10)/lam>theta/2
        C['fixed seed fractions']+=1


def scales():
    for H in range(61,401):
        for b in range(H+1,3*H+1):
            a=(b-H//4+1)//2
            if a<H:assert 3*a>=H
            C['factor-two crossings']+=1
        for d in range(0,1+H//40):
            assert Fraction(H,3)-2*d>=Fraction(H,4)
            C['distance margin']+=1


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    overlap()
    budget()
    scales()
    for k in sorted(C):
        print(k,C[k])
