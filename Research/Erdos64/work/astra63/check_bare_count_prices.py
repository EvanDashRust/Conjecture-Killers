"""Finite checks of the two-unit accounting in bare_count_prices.md."""
from fractions import Fraction as F
from itertools import product
from random import Random


def charge():
    n=0
    for a,b in product(range(1,100), range(1,320)):
        if b<2*a+3:
            continue
        g=F(b-2*a-1,b+1)
        assert b-2*a>=2+g*b/2
        assert 2*(b-a)-(b+2)>=g*(b+2)/6
        n+=1
    print("Two-unit margin checks",n)


def slots():
    rng=Random(512)
    n=0
    for _ in range(10000):
        B=rng.randrange(3,101)
        bare=rng.randrange(B+1)
        costs=[]
        u=bare
        for __ in range(rng.randrange(1,25)):
            k=rng.randrange(1,12)
            u+=rng.randrange(0,k+2)
            costs.extend(rng.randrange(1,20) for ___ in range(k))
        k=len(costs)
        assert u-2*k<=B
        r=rng.randrange(k+1)
        S=sum(costs[r:])
        assert u+S<=B+2*r+3*S
        if r==1 and u+S>8*B:
            assert 6*S>=u+S
        J=rng.randrange(1,400)
        bill=2*B+2+2*J*(B+2)+2*J*B
        assert bill<=(4*J+2)*(B+2)
        n+=1
    print("Slot and frontier charge checks",n)


def shells():
    n=0
    for L in range(3,100):
        for T in (1,3,17,511,2**100):
            # Coefficient of the fixed bill over successive shells
            # after division by each lower cutoff.
            value=F(2**L-1,2**(L-1)*T)
            assert value< F(2,T)
            n+=1
    print("Summed geometric coefficients",n)


def offset_test():
    n=0
    for T in (7,10,23,31):
        for D in range(1,T):
            for x in (0,7,82,312):
                covered=sum(any(abs(x-u)<=D for u in range(offset,400,T))
                            for offset in range(T))
                assert covered<=2*D+1
                n+=1
            for J in range(1,200):
                assert D+2 + 2*J*(30*D+2)+J*D <= (64*J+1)*(D+2)
    print("Offset footprints and last trigger",n)


if __name__=="__main__":
    charge()
    slots()
    shells()
    offset_test()
