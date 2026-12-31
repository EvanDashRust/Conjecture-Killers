"""Small exact tests of common odd windows in relative_interval_slots section 7.
This checks the arithmetic separately from the marked theorem.
"""
from itertools import combinations, product
from math import gcd
from random import Random
from collections import Counter
from fractions import Fraction as F

C = Counter()
R = Random(132177)


def valid(A,w,h):
    return all(2*((A>>i)&((1<<h)-1)).bit_count()>=h for i in range(w+2-h))


def sumset(A,B):
    s=0
    while B:
        b=B&-B
        s |= A<<(b.bit_length()-1)
        B-=b
    return s


def covers(A,l,u):
    mask=(1<<(u+1))-(1<<l)
    return A&mask==mask


def small_exact():
    for h in (1,3,5,7):
        bysize={w:[A for A in range(1<<(w+1)) if valid(A,w,h)] for w in range(h-1,9)}
        for a,b in product(bysize,repeat=2):
            for A in bysize[a]:
                for B in bysize[b]:
                    S=sumset(A,B)
                    assert covers(S,h-1,a+b-h+1)
                    C['two top slots, arbitrary valid end sets']+=1
        if h>1:
            # If each side may have (h-1)/2 values instead, choose a window
            # missing the middle and its reflected complement.
            Q=(1<<((h-1)//2))-1
            assert not ((sumset(Q,Q)>>(h-1))&1)
            C['below-half obstruction']+=1
    for h in (2,4,6,8):
        S=(1<<(h//2))-1
        assert valid(S,h-1,h) and not ((sumset(S,S)>>(h-1))&1)
        C['even cardinality obstruction']+=1


def random_menu(width,h):
    # Repeat an irregular block with an arbitrary phase. Enrich by extra
    # singletons. Test the input on every shifted window again.
    occ=set(R.sample(range(h),R.randint((h+1)//2,h)))
    A=sum(1<<i for i in range(width+1) if i%h in occ or R.randrange(8)==0)
    assert valid(A,width,h)
    return A


def random_classes():
    for _ in range(900):
        A = R.randint(2,5)
        s=R.randint(20,120)
        levels=[s,s]
        for j in range(R.randint(0,4)):levels.append(max(1,s//(A**R.randint(0,2))))
        total=1
        low,high,radius=0,0,0
        for v in levels:
            r=R.randrange(v,A*v)
            l=R.randint(1,r)
            u=2*l+r
            h=1+2*(v//20)
            assert h<=u-l+1
            M=random_menu(u-l,h)
            total=sumset(total,M<<l)
            low+=l
            high+=u
            radius+=r
        q=radius//10
        assert covers(total,low+q,high-q)
        assert high-q-2*(low+q)>=F(7,10)*radius
        C['multi-scale translated interval and signed surplus']+=1


def layers():
    for C0 in (2,4,6,10,100):
        for exp in range(1,10):
            A=(2*C0)**exp
            for steps in range(1,10):
                toll=sum(F(C0**i,A**i) for i in range(steps))
                end=sum(C0**i for i in range(1,steps+1))
                assert toll<=2
                assert end<=2*C0*(2*C0)**(steps-1)
                C['layer geometric sums']+=1
    # Middle and large marked branch exponents may be tiny but strict.
    for k in (F(1,100),F(1,10),F(1,2),F(1)):
        for q in (1,2,10,100):
            eta=k/(2*q)
            assert 1-k+q*eta==1-k/2<1
            C['top-price clipping exponents']+=1


if __name__=='__main__':
    small_exact()
    random_classes()
    layers()
    print('Common odd window controls')
    for k,v in sorted(C.items()):print(f'{k}  {v}')
    print('All assertions passed')
