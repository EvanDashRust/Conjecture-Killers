"""Arithmetic and small finite controls for hereditary_width and hereditary_fans."""
from itertools import combinations, product
from fractions import Fraction
from math import ceil
from random import Random


def clog(x):
    assert x >= 1
    x = Fraction(x)
    n = x.numerator.bit_length()-x.denominator.bit_length()
    return n + int(2**n < x)


def width(A):
    return max(r-l for i,l in enumerate(A) for j,r in enumerate(A[i:],i)
               if j-i==r-l)


def power(x):
    return x>=4 and x&(x-1)==0


def heights():
    n=0
    out=[]
    for a in [Fraction(1,k) for k in (8,9,21,40,57,128,2048,65537,10**9)]:
        k=ceil(32/a)
        beta=a/2**16
        theta=beta*a
        h=1
        while 2**h <= k*(2+clog(1/(beta*theta**h))):
            h+=1
        sigma=beta*theta**h
        power0=clog(64/(a*sigma))
        while theta**h*2**power0 < 2**47*(power0+2):
            power0+=1
        ps=[2**power0,2**power0+937,2**(power0+87)]
        for P in ps:
            assert sigma*P >= 64/a and theta**h*P >= 2**47*(P.bit_length()+1)
            for j in range(h+1):
                b=ceil(P*theta**j)
                D=ceil(beta*b)
                assert D>=sigma*P and (2*k+1)*D < Fraction(b,8)
                assert D<=2*beta*b
                for t in (D,D//2):
                    r=int(a*t)
                    assert r-2>a*t/2
                    assert k>2*ceil(Fraction(2*t-1,r-2))
                    assert k*(r-1)>2*t+1
                tiny=b//(2**46*(b.bit_length()+1))
                assert tiny and 2**39*tiny*(tiny.bit_length()+1)<=Fraction(b,128)
                w=int(sigma*P/4)
                assert Fraction(111*b,128)-3*w-1>Fraction(3*b,4)
                n+=1
        out.append((str(a),h,power0))
    print('tested price thresholds',n)
    print('alpha, h, log2 test price',out)


def pair():
    subsets=[v for r in range(1,7) for v in combinations(range(3,13),r)]
    rng=Random(7352)
    n=0
    for _ in range(20000):
        A=rng.choice(subsets)
        B=rng.choice(subsets)
        j=rng.randrange(1,32)
        if A[-1]>B[-1] or any(power(a+b+j) for a in A for b in B):
            continue
        gap=max([0]+[q-p for p,q in zip(B,B[1:])])
        w=width(A)
        if w+1>=gap:
            assert 2*w<=A[-1]-B[-1]+2*B[0]+j-3
        n+=1
    print('physical pair inequalities',n)


def sparse_strings():
    n=0
    for r in range(4,10):
        for mask in range(1<<(r-2)):
            S=[0]+[j for j in range(1,r-1) if mask>>(j-1)&1]+[r-1]
            if len(S)<4:
                continue
            for x,y in combinations(range(r),2):
                rows=[[i for i in S if i<y and (i<x)==sign] for sign in (0,1)]
                rows += [[i for i in S if i>x and (i<y)==sign] for sign in (0,1)]
                assert max(map(len,rows))*4>=len(S)
                for k,row in enumerate(rows):
                    for i in row:
                        A=(x,i) if k<2 else (0,x)
                        B=(y,r-1) if k<2 else (i,y)
                        assert max(A)<min(B)
                n+=1
    print('first-hit placements',n)


def images():
    n=0
    for seq in product((1,2,4,8,16,32),repeat=6):
        if any(power(seq[i]+seq[j]+j-i) for i,j in combinations(range(6),2)):
            continue
        for sign in (1,-1):
            assert len({seq[j]+j*sign for j in range(6)})==6
        n+=1
    print('power-image tests',n)


if __name__=='__main__':
    heights()
    pair()
    sparse_strings()
    images()
