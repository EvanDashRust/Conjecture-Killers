"""Finite arithmetic checks for small_moves.md, run with assertions."""
from fractions import Fraction
from itertools import product
from random import Random


def credit_check():
    rng=Random(64)
    paid=0
    count=0
    for H in (4,7,13,31,64,127):
        for B in (1,3,7,16):
            for _ in range(100):
                initial=q=rng.randrange(H+1)
                paidmin=0
                height2=0
                mins=0
                widths=0
                bad=0
                for block in range(12):
                    plain=rng.randrange(B+1)
                    q=min(H,q+2*plain)
                    height2+=4*plain
                    mins+=2*plain
                    n=rng.randrange(1,min(6,H//2)+1)
                    terms=[]
                    rem=H
                    for j in range(n):
                        b=rng.randrange(2,rem-2*(n-j-1)+1)
                        a=rng.randrange(1,b)
                        good=rng.choice((True,False))
                        # An arbitrary available interval of width at least b/5.
                        if b-a < (b+4)//5:
                            good=False
                        if good:
                            span=rng.randrange((b+4)//5,b-a+1)
                            lo=rng.randrange(a,b-span+1)
                        else:
                            lo,span=a,0
                            bad+=a
                        terms.append((a,b,good,lo,span))
                        rem-=b
                    units=rng.randrange(min(n+2,rem)+1)
                    m=units+sum(t[0] for t in terms)
                    w=sum(t[1]-t[0] for t in terms if t[2])
                    activate=w<=q
                    if not activate:
                        assert q+m < H
                    used=w if activate else 0
                    old=q
                    q=min(H,q+m-used)
                    assert 0<=q<=H
                    center2=2*m
                    if activate:
                        center2+=sum(2*(lo-a)+span for a,b,_,lo,span in terms)
                        widths+=sum(t[4] for t in terms)
                        paid+=1
                    assert 2*m<=center2<=2*(m+used)<=2*H
                    paidmin+=used
                    height2+=center2
                    mins+=m
                    assert paidmin<=initial+mins
                    assert height2<=2*(2*mins+H)
                    assert height2<=2*(H+(2*B+6)*(5*widths+bad))
                    count+=1
    return count,paid


def crossing_check():
    count=0
    for H in range(1,13):
        for ov,a,r,c,last in product((0,2*H),range(1,H+1),
                                     range(2,2*H+1),range(2*H+1),(0,2*H)):
            # twice the error, allowing half-integral reference costs.
            err=2*ov+2*a+r-2*c-last
            assert abs(err)<=8*H
            count+=1
    for H in range(1,101):
        for extra in (0,H,3*H,100*H):
            R=64*H+extra
            remaining=(Fraction(3,4)*R-5*H)/3
            assert remaining-H>=Fraction(R,8)
    return count


if __name__=='__main__':
    assert __debug__
    print('Steered prefixes and activations',credit_check())
    print('Crossing arithmetic',crossing_check())
