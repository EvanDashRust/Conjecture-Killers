"""Finite arithmetic and route tests for power_returns and gated_fold.
The graphs and menus here exercise local steps, not the asymptotic inputs.
"""
from itertools import combinations, permutations, product
from math import gcd
from random import Random
from sys import version_info

rng=Random(640052)


def interlacing():
    tests=pivots=0
    for n in range(2,9):
        for perm in permutations(range(n)):
            x=[5*k+2 for k in range(n)]
            y=[6*n+15+5*k for k in perm]
            d=[rng.randint(6,10) for _ in perm]
            s=[b-a-c for a,b,c in zip(x,y,d)]
            best=0
            prev=None
            for i in range(n):
                if y[i]<=y[best]:
                    best=i
                    pivots+=1
                else:
                    j=best
                    assert x[j]<x[i]<y[j]<y[i]
                    # Reversal traced on actual ordered sites
                    walk=list(range(x[j]+1))+list(range(y[j],x[i]-1,-1))+list(range(y[i],12*n+18))
                    assert len(walk)==len(set(walk))
                    new=len(walk)-1+d[i]-1+d[j]-1
                    H=12*n+17-new
                    sig=s[i]+s[j]-H
                    assert H==x[i]-x[j]+y[i]-y[j]-d[i]-d[j]
                    assert sig==2*(y[j]-x[i]) and (prev is None or sig<prev)
                    prev=sig
                    tests+=1
    print("variable-price signatures",tests,"prefix minima",pivots)


def paired():
    examples=0
    for k in range(1,9):
        n=2*k
        left=[3*i+1 for i in range(n)]
        for nested in (True,False):
            right=[7*n+2*i for i in range(n)]
            if nested:right.reverse()
            for choices in product(range(3),repeat=k):
                walk=[0]
                saving=0
                for i,(u,v) in enumerate(zip(left[::2],left[1::2])):
                    walk.extend(range(walk[-1]+1,u+1))
                    c=choices[i]
                    if not c:
                        walk.extend(range(u+1,v+1))
                        continue
                    a,b=right[2*i:2*i+2]
                    first=5+(i%4)+c
                    second=6+(i%5)
                    walk.extend((u,j) for j in range(first-1))
                    step=-1 if b<a else 1
                    walk.extend(range(a,b+step,step))
                    walk.extend((v,j) for j in range(second-1))
                    walk.append(v)
                    saving+=v-u-first-second-abs(a-b)
                walk.append(walk[-1]+1)
                assert walk[-1]-len(walk)+1==saving
                assert len(walk)==len(set(walk))
                examples+=1
    print("two-ear connector choices",examples)


def summands():
    tests=0
    for _ in range(9000):
        a=rng.randrange(1,38)
        cheap_sets=[(rng.randrange(-15,15),rng.randint(1,2)) for _ in range(4*a+6)]
        step=cheap_sets[0][1]
        shift=sum(z for z,_ in cheap_sets)
        first=[z for z,dt in cheap_sets if dt==1]
        if first:
            grid={shift}
            for _,dt in cheap_sets:
                grid |= {x+dt for x in grid}
            grid={t for t in grid if t%2==0}
        else:
            if shift%2:
                idx=next(j for j,(z,_) in enumerate(cheap_sets) if z%2)
                shift-=cheap_sets.pop(idx)[0]
            grid=set(range(shift,shift+2*len(cheap_sets)+1,2))
        low,high=min(grid),max(grid)
        assert grid==set(range(low,high+1,2))
        assert high-low>=4*a
        ds=[rng.randint(a,2*a) for _ in range(rng.randint(3,12))]
        odd=[d for d in ds if d%2]
        even=[d for d in ds if d%2==0]
        jumps=even+[x+y for x,y in zip(odd[::2],odd[1::2])]
        for j in jumps:
            assert j<=4*a
            grid|={x+j for x in grid}
        assert grid==set(range(low,high+1+sum(jumps),2))
        tests+=1
    print("small-menu grids with paired odd jumps",tests)


def exponents():
    # Integer hundredths of the exponent of D, suppressing polylog factors.
    cases=0
    for p in range(61):
        for d in range(p+1):
            if 3*d<=100:
                assert p+d<100 and min(100-d,65)>p
            else:
                assert 2*p-d<100
            for t in range(p,101):
                if t<=65:
                    assert min(t+d,2*t-d)<100
                elif t+d>=100:
                    assert t>p and t+p>=100
                cases+=1
    print("price/window exponent triples",cases)


def branch():
    cases=0
    for _ in range(30000):
        p=rng.randrange(1,100000)
        c=rng.randrange(1,2*p+1)
        branch=1<<rng.randrange(32)
        power_cap=c*c+p+branch
        if branch**4<=p**7:
            assert power_cap<=6*p*p
        else:
            # If D is the dyadic floor of a maximum >= branch:
            D=1<<(branch.bit_length()-1)
            assert p**7<(2*D)**4
            assert power_cap<=10*(D+1)**2
        cases+=1
    print("third-branch scale checks",cases)


if __name__=='__main__':
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    interlacing()
    paired()
    summands()
    exponents()
    branch()
    print("PASS. Local controls only.")
