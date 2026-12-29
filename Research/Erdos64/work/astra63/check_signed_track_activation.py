"""Checks parity endpoint corrections for signed_track_activation.md."""
from itertools import combinations, product
from math import gcd


def norm_set(X):
    d=min(X)
    g=gcd(*(x-d for x in X))
    return g, {(x-d)//g for x in X}


def add(X,Y):
    return {x+y for x,y in product(X,Y)}


def controls():
    count=0
    bank=[set(X) for r in (2,3,4) for X in combinations(range(1,8),r)
          if norm_set(X)[0] in (1,2)]
    for X in bank:
        g,A=norm_set(X)
        assert {min(X)+g*a for a in A}==X
        for Y in bank:
            f,B=norm_set(Y)
            R=add(X,Y)
            for x in X:
                for y in Y:
                    if x%2==max(X)%2 and y%2==max(Y)%2:
                        assert x+y in R and (x+y-max(R))%2==0
            if g!=1:
                continue
            for a in range(1,5):
                for width in range(0,24,2):
                    b=a+width
                    Z=set(range(a,b+1,2))
                    pairs=next((x,xp) for x,xp in product(X,X) if (x-xp)%2)
                    R=add(pairs,Z)
                    T=max(X)
                    assert all(c in R for c in range(a+min(X)+T,b+max(X)-T+1))
                    count+=1
    return count


if __name__=="__main__":
    print("Mixed-parity translated interval checks",controls())
