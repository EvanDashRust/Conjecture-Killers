"""Finite local controls for monotone_occupied_strips.md; no asymptotic proof."""
from itertools import product
from math import gcd
from random import Random
rng=Random(677)
assert __debug__

def all_orders():
    # Encode a weakly increasing list covering both rails by its coordinate steps.
    count=0
    for n in range(2,10):
        for seq in product([(1,0),(0,1),(1,1)],repeat=n):
            x=y=0
            A=[(x,y)]
            for a,b in seq:x+=a;y+=b;A.append((x,y))
            repx={u for u,v in A if sum(s==u for s,t in A)>1}
            repy={v for u,v in A if sum(t==v for s,t in A)>1}
            e=2*len(A)-x-y-2
            marked=[u in repx or v in repy or v in(0,y) for u,v in A]
            assert sum(marked)<=2*e+2
            for k,(u,v) in enumerate(A[1:]):
                if not(marked[k] or marked[k+1]):
                    assert (u,v)==(A[k][0]+1,A[k][1]+1)
            count+=1
    return count

def caps():
    # The exterior label is Z, the two caps are never used together.
    total=exceptional=0
    for dx1,dx2,dy1,dy2,v,w,c in product(range(1,8),range(1,7),range(1,8),range(1,7),
                                            [1,2,7],[1,2,8],[1,2,4,8]):
        A=v+2+dy1-dx1
        B=2+w+dy2-dx2
        C=v+w+dy1+dy2-dx1-dx2
        g=gcd(A,B,C)
        assert A+B-C==4 and g and 4%g==0
        if c%2: L,R=dx1+1+c,dx2+1+c
        else:
            L,R=v+dy1+1+c,dx2+1+c
            if 2*(1+c)%g:
                exceptional+=1
                assert g==4
        assert (L+R-dx1-dx2)%g==0
        total+=1
    return total,exceptional


def station_residue():
    # Test the priced switch placement rather than covering or asymptotic counts.
    for _ in range(2000):
        g=rng.randint(1,4)
        end=(2**(30+rng.randint(0,1)))%g
        common=rng.randint(0,g-1)
        orig=[0]
        widths=[rng.randint(3,30) for i in range(12)]
        left=[];right=[];s=0
        for i in range(12):
            s+=rng.randrange(100,500)
            orig.append(s)
            l=rng.randrange(1,20)*g+(common-s)%g
            left.append(l)
            right.append(rng.randrange(1,20)*g+(end+widths[i]-l)%g)
        for i in range(12):
            for j in range(i+1,12):
                c=orig[j+1]-orig[i+1]-widths[i]+right[i]+left[j]
                assert c%g==end
    return 2000


if __name__=="__main__":
    print("weak order strings",all_orders())
    tot,bad=caps()
    print("two-step cap tests",tot)
    print("direct cap residue failures repaired by detoured reference",bad)
    assert bad>0
    print("variable station-origin corrections",station_residue())
    print("OK. No finite test for asymptotic graph inputs.")
