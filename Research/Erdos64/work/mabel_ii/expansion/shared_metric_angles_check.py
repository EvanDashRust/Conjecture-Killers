"""Run python -B shared_metric_angles_check.py. Pure standard library."""
from bisect import bisect_left
from fractions import Fraction
from itertools import product
from random import Random

rng = Random(70816)


def scales():
    tests = 0
    for T,multiple,D in product((1,5,100,110007),(1,2,1000,100000),(1,2,70)):
        a = 100*(T+1)
        r = multiple*a
        q = 10**5*a
        R = 10**9*r
        G = 10**8*D*r*R
        # Walk projected before the final open leg, and the full final
        # extension inside a single ear, even at the larger price r.
        assert 2*T+1 < a and 2*T+r <= 2*r
        assert 3*(2*T+1)+3*a+3 < q//16-10
        assert R-4*a > 20*r
        assert 2*r+4*T < 1000*r
        # The many independent donors are available before asking for
        # any macroscopic constant-target window.
        assert (G//4-10*R)//(5*a) > D*(R+4*r+2)
        assert 200*r*(R+4*r+2)<G//100
        assert G//8-9*R>=G//20
        assert G//6-G//8>=G//30 and G//3-G//6>=G//20
        if multiple>=1000:
            assert r//3-r//4>7*a+1
            assert r//3+3*a<r//2
            assert r//4-2*a>0
        tests += 1
    return tests


def windows():
    tests = same = rejected = 0
    a = 3
    r = 1200
    for _ in range(15):
        # One plateau plus exterior margins on its own projected rail.
        starts = [i+rng.randint(-a,a) for i in range(-45*r,45*r,5*a)]
        assert min(y-x for x,y in zip(starts,starts[1:]))>2*a
        assert max(y-x for x,y in zip(starts,starts[1:]))<=7*a
        for x in range(-10*r,10*r+1,50):
            target = rng.randint(-9,9)
            if target == 0:
                same += 1
            else:
                nearby = x-15*r if target>0 else x+10*r
                old = starts[bisect_left(starts,nearby)]
                assert 10*r <= abs(x-old) <= 15*r
                assert (x-old)*target>0
                assert abs(x-old)+abs(target)>2*r+a
                rejected += 1
            tests += 1
    return tests,same,rejected


def powers():
    cases = 0
    for i in range(601,667):
        theta = Fraction(i,1000)
        eps = Fraction(1,10**5)
        sigma = 2*theta-1-eps
        gamma = (5*theta-3)/2-eps
        # In (1) H costs only logs and a is subpower.
        assert max((1-theta)*(Fraction(3,2)+eps),1-theta+sigma)<theta
        assert max(gamma+(1-theta)*(Fraction(3,2)+eps),1-theta+2*gamma)<theta
        cases += 1
    return cases


if __name__=="__main__":
    print("Price-threshold combinations",scales())
    print("Plateau tests, equal landings, reversed pairs",windows())
    print("Exponents up to two thirds",powers())
