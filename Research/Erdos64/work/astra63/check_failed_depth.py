"""Finite controls for the depth attenuation and rooted tag shift.

No exhaustive graph or new cycle-order search is performed.
"""
from fractions import Fraction
from itertools import product


def levels(b):
    # Feasible summaries of truncated binary trees.  Track number of low
    # leaves capped at 1, number of high leaves in first 2b capped at b,
    # number of tall nodes at level b capped at 2, and height capped at 2b.
    S={(0,0,1,0),(0,1,0,0)}
    # At depth 2b there can also be live subtrees of arbitrary height.
    S.add((0,0,0,0))
    for d in range(2*b-1,-1,-1):
        U={(0,0,1,0),(0,1,0,0)}
        for (a,x,y,p),(c,z,w,q) in product(S,repeat=2):
            h=1+max(a,c)
            t=int(h>=b) if d==b else min(2,p+q)
            U.add((h,min(1,x+z),min(b,y+w),t))
        S=U
    for h,low,high,tall in S:
        if h>=b and not low and tall<2:
            assert high>=b
    return len(S)


def arithmetic():
    ct=0
    for t in range(2,129):
        for s in (4,8,16,32,64,128):
            if s%(t&-t): continue
            for j in range(s.bit_length(),129+s.bit_length()):
                if ((1<<j)-s)%t==0:
                    k=2*(((1<<j)-s)//t)-1
                    assert k>=1 and k%2 and (k+1)*t+2*s==2**(j+1)
                    break
            else: raise AssertionError((t,s))
            ct+=1
    return ct


def masks():
    ct=0
    for j in range(7,14):
        p=1<<j
        # Work modulo p, no need to materialize the very large D.
        residues=set(range(p//4,p//2))|{(-k)%p for k in range(9)}
        complementary=residues & {(-x)%p for x in residues}
        assert complementary=={0}
        # D is > 16p.  Hence 2(D+p)+D/8 < 4D.
        assert 2*Fraction(1,16)+Fraction(1,8)<2
        ct+=1
    return ct


if __name__=="__main__":
    print("truncated binary summaries", [levels(b) for b in range(2,14)])
    print("odd tag path choices",arithmetic())
    print("symbolic masks",masks())
