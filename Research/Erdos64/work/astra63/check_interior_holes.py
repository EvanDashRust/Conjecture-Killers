"""Arithmetic checks only. Uses arbitrary displacement data for the boundary test."""
from random import Random
from math import sqrt,log2
from itertools import product

rng=Random(620)
rows=wins=ub=0
for _ in range(600):
    S=1<<rng.randrange(5,9)
    n=rng.randrange(4*S,8*S+1)
    X=0; rec=[]
    for i in range(n):
        typ=rng.randrange(7) # 0 omitted, 1 or 2 unit, others power
        a=1 if typ<3 else 1<<rng.randrange(2,S.bit_length()-1)
        rec.append((X,typ,a))
        X+=2+(rng.randrange(3,8) if rng.randrange(40)==0 else 0)
    for l,r in [(S,X),(2*S,X),(rng.randrange(S,2*S),rng.randrange(2*S,X))]:
        pm=U=V=spill=missing=0
        for x,t,a in rec:
            here=l<=x<=r
            prev=l<=x+S<=r
            if not t:
                missing+=here+prev
                continue
            if t<3:
                U+=here;V+=prev
                pm+=int(l<=x-1<=r)+int(l<=x+1<=r)
                spill+=int(here and (x-1<l or x+1>r))
            else:
                pm+=int(l<=x+a<=r)+int(l<=x-a+S<=r)
                spill+=int(here and x+a>r)+int(prev and x-a+S<l)
                if here and x+a>r:assert abs(x-r)<=a+2
                if prev and x-a+S<l:assert abs(x-(l-S))<=a+2
            if 3*S<=x<=X-S:assert 2*S<=x-a+S<=X
        # pm counts primary images with multiplicity, as in the proof
        # before applying the separate physical injectivity hypothesis.
        assert pm>=r-l+1+U-V-missing-spill-(X-2*n)-5
        wins+=1
    rows+=1
for L,B,C,D in product(range(12),range(12),range(12),range(12)):
    # L,U0. B,U1. C,U2. D,error. First-slice hole budget L-C+D
    # and mandatory L+B-1 distinct unit extras.
    if L+B-1>L-C+D:continue
    assert B+C<=D+1
    # Second-slice units in its predecessor lie in the first slice.
    assert B+D<=2*D+1
    ub+=1
tails=0
for a in range(50):
    for b in range(a,250):
        E=sum(2**((a+j)/2)*log2(2+2**(j-a)) for j in range(a,b+1))
        assert E<=4*2**((a+b)/2)*log2(2+2**(b-a))
        tails+=1
print("simulated rows and interior slices",rows,wins)
print("two unit-budget implications",ub)
print("geometric boundary sums",tails)
print("PASS finite arithmetic only")
