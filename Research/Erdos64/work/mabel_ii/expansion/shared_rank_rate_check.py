"""Rational margins in the variable-width fan proof."""
from fractions import Fraction as F
from math import ceil


def rates():
    tested = 0
    for num in range(1,101):
        a = F(num,100)
        J = ceil(2/a)
        for j in range(1,41):
            kappa = F(j,41*(J+4))
            eta = (J+1)*kappa
            assert eta>2*kappa and eta<1
            assert 1-eta>3*kappa
            assert 1+(1-eta)-1+kappa<1-(J-1)*kappa
            assert 1-J*kappa>kappa
            shrink = J-F(J*(J+1),2)*kappa
            assert a*shrink>1
            assert 1-eta-3*kappa==1-(J+4)*kappa>0
            assert 1-3*kappa>1-(J+4)*kappa
            tested += 1
    return tested


def colors():
    tested = 0
    for num in range(1,101):
        a = F(num,100)
        j = ceil(4/a)
        for i in range(1,21):
            kappa = F(i,21*(j+5))
            assert a*(1-kappa)>a/2
            assert 1-3*kappa>3*kappa
            assert 1-kappa-(j+4)*kappa==1-(j+5)*kappa>0
            assert 1-6*kappa>1-(j+5)*kappa
            tested += 1
    return tested


def growing():
    count = 0
    for j in [2,4,7,10,125,1024,10000]:
        for t in range(1,100):
            d = F(t,100)
            kappa = (1-3*d/4)/(j+4)
            eta = (j+1)*kappa+d/8
            assert 1-eta-3*kappa>=5*d/8
            assert eta-2*kappa>=d/8
            assert 1-(j-1)*kappa-(1-eta+kappa)>=d/8
            assert j*(1-(j+1)*kappa/2) >= j*(F(1,2)+3*d/8)
            count += 1
    return count


def interpolation():
    for d in range(1,1001):
        c = F(1,d)
        small = c*c/10**6
        assert small<F(1,512)
        assert c/512 - 24*small/c > c/600
    return 1000


if __name__=="__main__":
    print("Ordinary thresholds",rates())
    print("Two-color thresholds",colors())
    print("Interpolation margins",interpolation())
    print("Variable-depth margins",growing())
