"""Exact finite checks of the directional and interior three-price tests."""
from collections import Counter
from itertools import combinations
from random import Random
from math import gcd


def bits(mask):
    while mask:
        s=mask&-mask
        yield s.bit_length()-1
        mask ^= s


def low(n):
    return (1<<n)-1


def shifts(A,B):
    out=0
    for b in bits(B):
        out |= A<<b
    return out


def directional():
    # Test both directions even when the reference c and the target offset
    # differ. The actual set sums are formed independently of the test.
    rng=Random(8713335)
    count=Counter()
    for _ in range(10000):
        n=rng.randrange(40,240)
        A=rng.getrandbits(n+1)
        B=rng.getrandbits(n+1)
        C=sorted(set(rng.randrange(10) for i in range(16)))
        T=shifts(shifts(A,B),sum(1<<u for u in C))
        D=n+1-A.bit_count()-B.bit_count()
        for orient in (1,-1):
            if orient>0:
                AA=list(bits(A))
                BB=list(bits(B))
            else:
                AA=sorted(n-x for x in bits(A))
                BB=sorted(n-x for x in bits(B))
            v=rng.randrange(-12,25)
            c=rng.choice(C)
            U=[orient*(x-c) for x in C if orient*(x-c)>=0]
            H,k=max(U),len(U)-1
            if not k:
                continue
            g=gcd(*U)
            reach=H*(3+(2*H+g*k-1)//(g*k))
            t=n+orient*(v-c)
            deficit=t+1-sum(x<=t for x in AA)-sum(y<=t for y in BB)
            assert deficit<=D+abs(v-c)
            if D+abs(v-c)>=k:
                continue
            if not any((t-x-y)%g==0 and t-x-y>=reach for x in AA for y in BB):
                continue
            assert (T>>(n+v))&1
            count["plus" if orient==1 else "minus"]+=1
            count['gcd']+=int(g>1)
            count['gain']+=D>=0
            count['shifted']+=c!=v
    for k in range(1,50):
        m=2000
        T=shifts(shifts(low(m),low(m)),low(k+1))
        n=2*m+k-1
        assert not T>>n and n>=5*k and n+1-2*m==k
        count["tight_misses"]+=1
    print("Directional cuts",dict(sorted(count.items())),flush=True)


def translated():
    count=tight=0
    # Enumerate misses. Check counts on every interval, including both ends.
    for n in range(4,7):
        for A,B in combinations(range(1,1<<(n+1)),2):
            D=n+1-A.bit_count()-B.bit_count()
            AB=shifts(A,B)
            for v in range(1,n):
                z=n+v
                C=[c for c in range(n+1) if not (AB>>(z-c))&1]
                if not C:
                    continue
                r=min(v,n-v)
                h=max(min(abs(t-x) for x in C) for t in range(v-r,v+r+1))
                K=(n+r-1)//r
                E=D+4*h
                assert D+2*h>=0
                count+=1
                tight+=D+2*h==0
                for S in (A,B):
                    for l in range(1,n+2):
                        target=l*S.bit_count()
                        vals=[((S>>i)&low(l)).bit_count() for i in range(n+2-l)]
                        assert all(abs((n+1)*u-target)<=2*K*E*(n+1) for u in vals)
                        assert all(abs(a-b)<=E for i,a in enumerate(vals)
                                   for b in vals[i+1:i+r+1])
    print("Translated-window misses",count,"tight complement bounds",tight,flush=True)


def deterministic():
    # Exercise the nonvacuous large-n inequalities (5), using one full
    # third window. The two main sets are not required to be half separately.
    rng=Random(78013)
    totals=0
    for n in (200000,400000,520000):
        k=499
        for i in range(90):
            # Costs are represented by residue masks and complete stripes.
            eta=rng.randint(23,77)
            assert n%100==0
            v=rng.randint(n//4,3*n//4)
            z=n+v
            c=v-200
            t=n//5
            assert t<=z-c<=2*n-t and t>=10*k
            # A has eta residues, B the complementary count (not
            # necessarily the complementary residues), on [0,n-1].
            A=set(rng.sample(range(100),eta))
            B=set(rng.sample(range(100),100-eta))
            D=1
            E=1
            K=4
            assert k>D+4*K*E
            assert min(eta,100-eta)*(n//100)*(t//4+1)>2*K*E*(n+1)
            # C is the full range 0..n, C1 only c..c+k.
            # For a fixed pair of residues all their price sums differ
            # by 100 and run through the full interval of quotient sums.
            a,b=next(iter(A)),next(iter(B))
            u=c+(z-a-b-c)%100
            assert c<=u<=c+k and (z-a-b-u)%100==0
            assert 0<=(z-a-b-u)//100<=2*(n//100-1)
            totals+=1
    # An endpoint really can be missed even with all limiting hypotheses.
    # Three sets in upper halves, one of their two boundary targets below
    # the smallest sum. This is not a control on ordinary raw bodies.
    for n in range(10,60,2):
        A=low(n+1)^low(n//2+1)
        T=shifts(shifts(A,A),low(n+1))
        assert not ((T>>n)&1) and ((T>>(2*n))&1)
    print("Asymmetric finite window tests",totals,"single-boundary misses",25)


if __name__=="__main__":
    assert __debug__
    directional()
    translated()
    deterministic()
