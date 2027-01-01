"""Exact finite checks for the short-row obstruction and the two-prefix test."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from random import Random
from collections import Counter


def binary(q):
    return not (q.denominator & (q.denominator-1))


def next_power(z):
    q=F(1)
    while q<=z:
        q*=2
    while q>2*z:
        q/=2
    return q


def steps():
    counts=Counter()
    for base in [3,5,7,11,16,23,32,49,64,93,128,256,512,1024]:
        for i in range(base,2*base):
            t=F(i,base)
            z=2-t
            for k in range(24):
                q=next_power(z)
                if q==2*z:
                    assert binary(t)
                    counts["terminating"]+=1
                    counts["depth_sum"]+=k
                    break
                v=q-z
                assert (0<v<z and binary(v)==binary(z))
                z=v
            else:
                assert not binary(t)
                counts['surviving_24']+=1
    print("Exact normalized descents",dict(sorted(counts.items())),flush=True)


def signed_drop():
    # For a fractional starting height and many distances the center remains
    # in the usable overlap, even after repeated changes of reflecting power.
    counts=Counter()
    rng=Random(202771)
    for _ in range(20000):
        p=1<<rng.randrange(12,52)
        r=rng.randint(1,64)
        n=2*r
        a=b=rng.randrange(p//8,p)
        turns=0
        while a>10*n:
            q=1<<a.bit_length()
            if min(q-a,2*a-q)<20*n:
                break
            assert b-a in (0,-1-r)
            h=b+b-q+1+r
            assert 0<h<=b
            lo=q-r-b
            assert lo>=1
            assert q//2-5*n>=lo and q//2+5*n<=b
            a=q-a
            b=q-1-r-b
            assert b-a in (0,-1-r)
            turns+=1
        counts["pairs"]+=1
        counts["drops"]+=turns
        counts["max_in_one_pair"]=max(counts["max_in_one_pair"],turns)
    print("Alternating offsets in exact drops",dict(sorted(counts.items())),flush=True)


def tests():
    # Nonzero simultaneous dyadic differences have rational ratio.
    # Enumerate also rational ratios that really can have two such changes.
    for k in range(16):
        for d in range(1,1024):
            z=d<<k
            f=isqrt(z*z//2)
            assert 2*f*f<=z*z<2*(f+1)*(f+1)
            assert 2*f*f!=z*z
            assert 3*((4*z)//3)<=4*z<3*((4*z)//3+1)
    dyads={F(i,64) for i in range(1,129)}
    pairs=0
    for a,b in combinations(sorted(dyads),2):
        assert b*b!=2*a*a
        pairs+=1
    assert any(b==3*a for a in dyads for b in dyads)
    assert all(not binary(F(4,3)*F(2)**j) for j in range(-16,17))
    print("Irrational cutoff roundings",16*1023,
          "positive dyadic pairs",pairs,"rational control",F(3,2)/3,flush=True)


def menus():
    counts=Counter()
    rng=Random(71218)
    for _ in range(5000):
        k=rng.randint(1,6)
        b=[rng.randint(20,100) for _ in range(k)]
        idx=b.index(max(b))
        true=[]
        for t in b:
            terms={1}
            a=isqrt(t*t//2)
            for u in [a,t]:
                while 2*sum(x<=u for x in terms)<u:
                    terms.add(rng.randint(1,u))
            true.append(terms)
        v=rng.randint(0,12)
        for j in [0,1,2]:
            z=isqrt(b[idx]*b[idx]//2)
            goals=b.copy()
            goals[idx]=[1,z,b[idx]][j]
            A={v}
            lower=1
            for V,u in zip(true,goals):
                U={x for x in V if x<=u}
                A={a+t for a,t in product(A,U)}
                lower+=len(U)-1
            B=sum(goals)
            assert min(A)==v+k and max(A)<=v+B
            assert 2*len(A)>=2*lower>=B-2*k
            counts["arm_tests"]+=1
            counts["extra_shift"]+=v>0
            counts["tiny_residual"]+=k==1 and j==0
    print("Actual sumset choices on synthetic arms",dict(sorted(counts.items())),flush=True)


def digits():
    # Signed powers, telescoping and instability close to a dyadic cutoff.
    c=Counter()
    for x in range(4096):
        def count_runs(q):
            return (q & ~(q>>1)).bit_count()
        for j in range(14):
            y=1<<j
            for s in [-1,1]:
                if x+s*y>=0:
                    assert abs(count_runs(x)-count_runs(x+s*y))<=1
                    c["carries"]+=1
    rng=Random(291516)
    for _ in range(5000):
        n=rng.randint(32,1024)
        P=1<<rng.randrange(18,59)
        b=rng.randint(P,2*P)
        a=2*P-b
        values=[2*P]
        while a>64*n:
            d=1<<a.bit_length()
            if min(a-d//2,d-a)<=64*n:
                values.append(min([d//2,d],key=lambda v:abs(v-a)))
                break
            assert d<values[-1]
            values.append(d)
            a=d-a
        x=sum(z*(-1)**j for j,z in enumerate(values))
        assert abs(x-b)<=64*n
        assert count_runs(x)<=len(values)
        c["unwinding"]+=1
        T=65*n
        if 4*T>=P:
            continue
        h=(4*T).bit_length()
        for v in [4*P//3-64*n,4*P//3+64*n]:
            target=4*P//3>>h
            assert v>>h==target
            assert count_runs(v)>=count_runs(target)==(target.bit_length()+1)//2
            c["leading"]+=1
    print("Finite digit certificates",dict(sorted(c.items())),flush=True)


def exceptional():
    # At a dyadic nominal height, density 1/2-O(n/P) with a cheap price,
    # no requirement on early runs. All pair tests survive on n sites.
    c=Counter()
    for n in (16,32,64,128,256):
        P=64*n*n
        for x,y in combinations(range(n),2):
            # Small prices 4n+1,4n+2, large interval P/2+1 .. P-8n.
            # Compare the three possible pair types by their two endpoints.
            v=y-x
            lo,hi=4*n+1,4*n+2
            a,b=P//2+1,P-8*n
            assert 8*n<2*lo+v<=2*hi+v<16*n
            assert P//2<a+lo+v<=b+hi+v<P
            assert P<2*a+v<=2*b+v<2*P
            assert b-a+1+2>=P//2-8*n
            c["pairs"]+=1
        c["instances"]+=1
    print("Dyadic endpoint controls",dict(sorted(c.items())),flush=True)


if __name__=="__main__":
    assert __debug__
    steps()
    signed_drop()
    tests()
    menus()
    digits()
    exceptional()
