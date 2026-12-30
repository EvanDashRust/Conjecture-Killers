"""Arithmetic controls for the finite folded lemma. Standard Python."""
from itertools import combinations
from math import gcd
from random import Random

def accepted(z,g):
    odd=g//(g&-g)
    if z%(g&-g):return False
    x=1%odd
    y=z%odd
    while x!=y:
        x=x*2%odd
        if x==1%odd:return False
    return True

def tests():
    count=0
    rng=Random(6430)
    for g in range(1,361):
        q=g&-g
        for rep in [0]+([g//2] if g%2==0 else []):
            p=rep+g*rng.randrange(1,9)
            for _ in range(80):
                i=rng.randrange(p+1)
                c=max(1,q//2)<<rng.randrange(9)
                Y=p-i+c
                X=i+c
                assert accepted(X+Y+rep,g)
                count+=1
    print("high offers and two choices of tip",count)

def fill():
    arithmetic=instances=0
    for p in range(8,8000,8):
        q=2*(p&-p)
        R=1<<(p.bit_length()-1)
        if q==2*p:
            possible={(min(a,2*p-a)) for a in range(2,p+q//4) if a!=p}
            assert len(possible)<=p-2 and 1 not in possible
        else:
            assert R>=q and R-3>2*(q//4-1)
            assert accepted(R,2*p)
        arithmetic+=1
    for p in (8,16,24,40,56):
        q=2*(p&-p)
        interval=set(range(2,p+q//4))
        for holes in combinations(sorted(interval),q//4-1):
            vals=interval.difference(holes)
            assert len(vals)==p-1
            target=2*p if q==2*p else (1<<(p.bit_length()-1))
            assert any(target-x in vals for x in vals)
            instances+=1
    print('density inequalities',arithmetic,'sets with holes',instances)

if __name__=='__main__':
    assert __debug__
    tests()
    fill()
