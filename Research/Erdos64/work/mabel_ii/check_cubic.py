"""Integer tests of the grid, kernel rates and constants in cubic_reach.md."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from random import Random
from check_models import path_test


def two_rows():
    c=Counter()
    for p in range(3,14):
        for q in range(1,(p+1)//2):
            d=p+q
            for u in [4,7,13]:
                v=(p-q)*u-1
                while v<d+2 or gcd(v,u)!=1:
                    v+=1
                S=set(range(u,p*u+1,u))|{v+t*u for t in range(q+1)}
                assert len(S)==d+1
                for X in range(d,min(v,d*d)):
                    for Y in [X-d+2,d*d+3]:
                        first=[[v+i*u] for i in range(q+1)]+[
                              [u*i,v+q*u] for i in range(1,p+1)]
                        mid=[u+v]*(X-d)+[v]*(Y-2-X+d)
                        words=[a+mid+list(reversed(b)) for a,b in zip(first,first[::-1])]
                        path_test(S,d+1,X*u+Y*v,words)
                        c["rectangles"]+=1
                        c["paths"]+=len(words)
    print("Two adjacent layers",dict(sorted(c.items())),flush=True)


def small_group():
    rng=Random(41640)
    c=Counter()
    for _ in range(4000):
        t=rng.randint(1,10)
        h=rng.randint(1,12)
        A=[(-t,rng.randrange(h)),(rng.randint(1,t),rng.randrange(h))]
        A.extend([(rng.randint(-t,t),rng.randrange(h)) for j in range(3)])
        # Reach pairs by walks, then reorder a shortest representation of
        # a small element. No dependence on the absolute modulus.
        L={(0,0):[]}
        for j in range(rng.randint(3,15)):
            W=list(L)
            for a,b in W:
                for y,z in A:
                    L.setdefault((a+y,(b+z)%h),L[a,b]+[(y,z)])
        end=rng.choice([w for w in L if abs(w[0])<=t])
        P=L[end]
        plus=[(x,y) for x,y in P if x>0]
        minus=[(x,y) for x,y in P if x<=0]
        a=b=0
        seen={(0,0)}
        while plus or minus:
            i,j=(minus if (a>=0 and minus) or not plus else plus).pop()
            a+=i
            b=(b+j)%h
            assert abs(a)<=t and (a,b) not in seen
            seen.add((a,b))
        assert (a,b)==end and len(seen)<=h*(2*t+1)
        c["small_targets"]+=1
        c["moves"]+=len(P)
    print("Small signed coordinates",dict(sorted(c.items())),flush=True)


def bounds():
    c=Counter()
    for d in range(2,5001):
        m=max(5000*d*d,125*d**3)
        B=500*d
        for m in [m,m+1279*d]:
            r=m//(1280*d)
            assert 1500*r*d>=m
            assert 1200*r*d < m-(d+4)*d
            assert m>2*d*(4*B+d+4)
            assert m> (9*d+4)*(10*d+1)*d
            assert m>=125*d**3
            c["thresholds"]+=1
        for h in range(max(1,d-100),d+1):
            j=d-h
            if j and 10*j*j<=h-j:
                assert 2*j<h and 2*h>h+j+Fraction(1,10)
                assert 10*h*(j+Fraction(1,10))<10*(j+1)*(h+j+Fraction(1,10))
                assert j*j*m*m > (3+j)*m*d*h*h+2*d*m*d*h
                c["two_layer"]+=1
    assert 4*10*200<3*2700
    assert 9*200*300==2*100*2700
    # All multiples remaining inside a third of the circle.
    for m in range(7,240):
        for a in range(1,m):
            for j in range(1,m+1):
                b=j*a%m
                if 3*min(b,m-b)>=m:
                    break
                assert 3*j*min(a,m-a)<m
                c["arcs"]+=1
    print("Scale and Fourier bounds",dict(sorted(c.items())),flush=True)


if __name__=="__main__":
    assert __debug__
    two_rows()
    small_group()
    bounds()
