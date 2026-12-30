"""Arithmetic and combinatorial tests for the summed-cap and width-exit proofs."""
from random import Random
from itertools import combinations,product
from math import gcd
from fractions import Fraction


def grids():
    checks=0
    def shift(j):
        B=1<<j
        return (B*(1+j%2)-1)//3
    for j in range(3,15):
        B=1<<j
        assert shift(j)%(B//2)==shift(j-1)
        for i in range(-B,B):
            assert any((i-x)//B==(i+B//8-x)//B for x in (0,shift(j)))
            checks+=1
    print('nested grid checks',checks)


def power(x):
    return x>0 and not x&(x-1)


def ordered_contacts():
    checks=0
    for n in range(2,15):
        for D,E in product((1,2,4,8,16),repeat=2):
            if E>D:
                continue
            for i,j in combinations(range(n),2):
                same=i+D==j+E
                if same:
                    assert D+E+j-i==2*D
                for S in (4*D,8*D,16*D):
                    assert (j+D==i-E+S)==(D+E+j-i==S)
                    checks+=1
    print('signed image identities',checks)


def paired_low_labels(rng):
    tests=0
    for n in (25,50,100,200,1000):
        for _ in range(300):
            d=rng.randrange(1,n//5)
            # Fixed displacement, fixed high and low sets in each ordered column.
            L=[(x,x+d,rng.randrange(12)) for x in range(n-d)
                   if rng.randrange(3)==0]
            rng.shuffle(L)
            selected=[]
            promoted=set()
            def clear(a,b):
                return all(y<a or b<x for x,y,_ in selected)
            for x,y,t in L:
                if t in promoted or not clear(x,y):
                    continue
                for a,b,c in L:
                    if c==t and (y<a or b<x) and clear(a,b):
                        selected.extend([(x,y,t),(a,b,t)])
                        promoted.add(t)
                        break
            remainder=[(x,y,t) for x,y,t in L if clear(x,y) and t not in promoted]
            for color in {v[-1] for v in remainder}:
                starts=[x for x,_,t in remainder if t==color]
                assert max(starts)-min(starts)<=d
            assert len([1 for x,y,t in L if not clear(x,y)])<=(2*d+1)*len(selected)
            tests+=1
    print('paired low-label geometry',tests)


def angular():
    checks=0
    for d in (256,512,1024):
        for t in range(32,d//8+1):
            E=Fraction(t,d)
            r=3*t//4
            assert Fraction(d+r,2*d)<=Fraction(9,16)
            assert d-r-1>=(1-E)*d
            assert d-r+1<=(1-E/2)*d
            for B,D in ((8,1),(256,2),(1024,32)):
                P=d*64
                for rounding in (-B+1,B-1):
                    low=max(0,(d-r-1)*64*B)+rounding+2*D
                    high=(d-r+1)*64*B+rounding+2*D
                    assert high<=B*P<=low+2*B*E*P
                    checks+=1
    print('angular endpoints and rounding',checks)


def widths():
    n=0
    for F in (1,2,7,31,100,1000):
        h=(256*F-1).bit_length()+1
        k=2**(h-1)
        for U in (2**30,2**60):
            a=U//(2*F)
            assert k>2*((U-2)//(a-2)+1)
            assert k*(a-1)>U+1
            for eps in (Fraction(1,1000),Fraction(1,5),Fraction(1,2)):
                eta=eps/(16*(h+1))
                assert h*eta<eps/8
                n+=1
    print('density and fixed-height inequalities',n)


if __name__=='__main__':
    grids()
    ordered_contacts()
    paired_low_labels(Random(20261230))
    angular()
    widths()
