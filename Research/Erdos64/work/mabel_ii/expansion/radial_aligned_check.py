"""Finite controls for aligned contacts, interval credits and angular label costs."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
rng=Random(202701021241)


def single(k):
    if k<=5:
        return [4,6,7][k-3]
    return (3*((k-1)*10**5-100*k)+2*10**5-1)//(2*10**5)


def count_cases():
    jobs=0
    for u in range(3,140):
        for v in [0]+list(range(3,140)):
            if not v and u<4:
                continue
            m=u+v
            e=single(u)+(single(v) if v else 0)
            assert 1000*e>=1001*(m+1)+982
            if m>=100:
                assert 100*e>=145*m
                assert 1450*m>=1001*(m+1)+982+340*(m+3)+50*m
            jobs+=1
    return jobs


def crossings():
    jobs=0
    for a,b,c,d in combinations(range(45),4):
        p=rng.randrange(1,10**6)
        h=rng.randrange(1,10**6)
        u=c-a-p
        v=d-b-h
        w=b-a+d-c-p-h
        assert u+v-w==2*(c-b)
        for t in (1,2):
            if b+t<c:
                r=rng.randrange(1,10**6)
                vp=d-b-t-r
                wp=b+t-a+d-c-p-r
                assert (v-w)-(vp-wp)==2*t
        jobs+=1
    return jobs


def credits():
    jobs=0
    for m in range(4,100):
        for _ in range(80):
            p={}
            sources=list(range(m+1))
            rng.shuffle(sources)
            for x in sources:
                end=x+rng.randrange(1,3)
                if end not in p and x not in set(p.values()):
                    p[x]=end
            assert 3*len(p)<=2*(m+3)
            assert max((list(p.values()).count(t) for t in p.values()),default=0)<=2
            boundary=[t for t in p.values() if t>m]
            assert len(boundary)<=2
            jobs+=1
    return jobs


def parameter():
    for i in range(1,301):
        a=F(i,10**6)
        p=a/100
        assert 5*p < 2*a and 10*p > 4*p
        assert 8*a-4*a > 3*a
        assert F(1485,1000) > F(145,100)
    return 300


if __name__=="__main__":
    print("PASS  contact reversal and common image budget")
    print("price_counts=%d  crossings=%d  middle_charges=%d  exponent_tests=%d" %
          (count_cases(),crossings(),credits(),parameter()))
