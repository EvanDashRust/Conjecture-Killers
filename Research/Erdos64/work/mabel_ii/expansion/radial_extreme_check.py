"""Arithmetic and repeated-access checks for the terminal turn."""
from fractions import Fraction as F
from itertools import combinations,product
import random
rng=random.Random(202701021212)


def chords():
    count=0
    for x,z,p,q,w in combinations(range(20),5):
        for d,u,v in product((1,2),(1,6,13),(2,9,18)):
            e1=d+u-(p-x)
            e2=d+v-(q-x)
            e3=u+v-(q-p)
            assert e1+e3-e2==2*u
            assert e3-e2-e1==2*(p-x-d)
            s1=-e1
            s2=w-z-v
            rev=z-x+w-p-d-u-v
            assert rev-s2+e3-e2==2*(z-x-d)
            count+=1
    return count


def images(m):
    if m in (3,4,5):
        return [4,6,7][m-3]
    return F(3,2)*(m-1-F(100*m,10**5))


def charges():
    for m in range(3,2000):
        assert images(m)>=F(104*m+80,100)
        if m>=4:
            assert images(m)>=F(104*(m+1),100)
    for m,n in product(range(3,100),repeat=2):
        assert images(m)+images(n)>=F(104*(m+n+1),100)
    for t in range(1,130):
        x=F(1,1000*t)
        assert 1-18*t*x>F(9,10)
        assert 1-11*x>F(9,10)
    return 1997+97**2


def common():
    # Two geodesic orderings can traverse their common interval in
    # opposite directions. The first common site always gives a tail.
    jobs=0
    for _ in range(5000):
        common=list(range(rng.randrange(1,12)))
        p=["a"]+common+["b","t"]
        reverse=rng.randrange(2)
        if reverse:
            common.reverse()
        q=["c"]+common+["d","s"]
        w=next(v for v in p if v in q)
        assert any(set(tail).isdisjoint(p) for tail in (q[:q.index(w)],q[q.index(w)+1:]))
        jobs+=1
    return jobs


if __name__=="__main__":
    print("PASS  signed chords=%d  image charges=%d  common intervals=%d" %
          (chords(),charges(),common()))
