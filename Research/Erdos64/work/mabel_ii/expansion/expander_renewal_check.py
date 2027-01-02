"""Finite ledger and scale checks for double endpoint renewal."""
from fractions import Fraction as F
from random import Random


def exponents():
    checks=0
    for n in range(1,500):
        w=F(n,1000)
        u=(1-2*w)/10
        e=w+u
        g=e+u
        b0=2*e+u
        b1=b0+u
        assert 0<w<e<g<1-w
        assert 2*e<b0<b1<1
        assert 1+w-e<1 and g+w<1
        checks+=1
    print("strict power schedules",checks)


def ledger():
    # A created tree avoids all past off-tree commitments. Only newly
    # committed sites ever need the uniform law bound for that tree.
    rng=Random(76143)
    births={}
    held=[]
    made=0
    checks=0
    total=0
    D=1000

    def add():
        nonlocal made
        births[made]=total
        held.append(made)
        made+=1
        return made-1

    def check():
        nonlocal checks
        for v in held:
            assert 0<=total-births[v]<=2*D
            checks+=1

    for j in range(4000):
        start=total
        if not j:
            temp=add()
            total+=rng.randrange(1,D//5)
            left,right=add(),add()
            check()
            held.remove(temp)
        else:
            if rng.randrange(2):
                first,arrive=add(),add()
                spare=add()
                total+=rng.randrange(1,D//5)
                check()
                held.remove(first)
                held.remove(spare)
                held.remove(right)
                right=arrive
            new=add()
            check()
            total+=rng.randrange(1,D//5)
            held.remove(right)
            right=new
            new=add()
            check()
            total+=rng.randrange(1,D//5)
            held.remove(left)
            left=new
        total+=rng.randrange(1,D//5)
        check()
        assert set(held)=={left,right}
        assert min(births[v] for v in held)>=start
        assert 0<total-start<D
    print("renewals and age comparisons",made,checks)


if __name__=="__main__":
    exponents()
    ledger()
