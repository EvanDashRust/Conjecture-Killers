"""Finite arithmetic controls for the extension with arbitrary poor terms."""
from fractions import Fraction
from random import Random
from collections import Counter
rng=Random(641111)
stats=Counter()

for _ in range(20000):
    k=rng.randrange(1,35)
    units=rng.randrange(0,k+22)
    w=units-k
    j=max(1,w)+rng.randrange(12)
    gamma=Fraction(1,4)
    S=units
    lo=hi=units
    charge=loss=gift=0
    for i in range(k):
        d=rng.randint(1,70)
        b=3*d+8+rng.randrange(20)
        assert b-2*d>=1+gamma*b
        kind=rng.choice(["good","large","small"])
        l=rng.randint(d,(b-2)//2) if kind=="good" else d
        S+=l
        if rng.randrange(2):
            lo+=d;hi+=b;gift+=b
        elif kind=="good":
            lo+=l;hi+=2*l+2
        elif kind=="large":
            lo+=d;hi+=d;charge+=d+1
        else:
            x=rng.randint(d,b)
            y=rng.randint(x,b)
            lo+=x;hi+=y
            loss+=x-d+b-y
    assert hi-2*lo>=gamma*gift-w-charge-3*loss
    assert hi-2*lo>=gamma*gift-j-charge-3*loss
    stats["allowance packets"]+=1

for power in range(18,42):
    D=1<<power
    for gamma in [Fraction(1,1),Fraction(2,9),Fraction(1,100)]:
        for Q in [20, 81, int(D*gamma/1025)]:
            X=Q/gamma
            if Q<10 or D<=1024*X:continue
            K=(D+Q)/2
            assert D-2*Q-(D/2-4*Q)-Q>=K
            assert 2*X<D/2-4*Q
            assert 3*(D/2-4*Q)>D+3*Q/2
            assert D-2*Q-X-1>K
            assert D/2-9*Q+D/4-40*Q-33*Q-Q>=K
            assert D/4>140*X
            assert 16*Q+17*Q+1+70*X+K/2<D/2-7*Q
            stats["two dispersion tests"]+=1

for R in range(2,60):
    for d in range(1,80):
        p=4*R*(d+1)
        assert p-R*d-(R-1)>=3*Fraction(p,4)
        stats["individual terms after joins"]+=1
for k,v in sorted(stats.items()):print(k,v)
