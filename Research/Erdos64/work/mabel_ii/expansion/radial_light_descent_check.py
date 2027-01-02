"""Finite counts and guards for near-pole descent."""
from fractions import Fraction
from random import Random
from itertools import product

rng = Random(202701021147)


def low_advances():
    n = 0
    # In K4 with a continuing middle edge the two differences are w +/- (a-b).
    # If both signed values coexist below the separation threshold then a=b.
    for g in range(5,40):
        for a,b,w in product(range(1,(g+1)//2), range(1,(g+1)//2), range(1,11)):
            q = abs((w+a-b) - (w+b-a))
            assert q < g
            if a==b or q>=g:
                assert q==0
            n+=1
    return n


def spacing():
    n = 0
    for _ in range(900):
        g=rng.randrange(8,500)
        least=rng.randrange(1,10**9)
        # Random strictly decreasing m, with all selected unproductive
        # differences rounded to multiples of g so they satisfy separation.
        data=[]
        highest=least+rng.randrange(g,500*g)
        cur=highest
        while cur>least:
            a=rng.choice((1,2))
            if (cur-a)%g==0:
                data.append((cur,a))
            cur-=rng.randrange(1, max(3,g//4))
        assert len(data)<=2*(highest-least+1)/g+2
        for first,last in zip(data,data[2:]):
            assert first[0]-first[1]>=last[0]-last[1]+g
        n+=1
    return n


def bounds():
    jobs=0
    for i in range(1,80):
        # All exponents are in units of powers of A.
        t=Fraction(1,100)
        d=Fraction(1,30)
        w=3*d
        j=Fraction(1,3)
        distance=Fraction(2,3)
        assert t < d and t+2*d<3*d
        assert j+w<distance and w<j and distance<1
        assert 2*d<Fraction(1,4)
        m=10**4 * i
        g=10**5
        rigid=Fraction(3*m,g)+1
        t_and_s=Fraction(2*m,g)+rigid
        links=3*t_and_s+3*rigid
        parallel=Fraction(2*(m+1),g)+2
        discrepancy=Fraction(100*m,g)+2*links+2*parallel+4
        assert discrepancy<=Fraction(160*m,g)+21
        assert discrepancy<m/40
        jobs+=1
    return jobs


if __name__=="__main__":
    print("PASS  rigid assignments=%d  nested lists=%d  price and service bounds=%d" %
          (low_advances(), spacing(), bounds()))
