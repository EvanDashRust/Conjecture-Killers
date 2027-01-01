"""Exact arithmetic checks for the low-price normalization.
All alternatives are sets of integer prices. No test assumes a graph realizes
an arbitrary numerical menu as an ordinary slot.
"""
from collections import Counter
from itertools import combinations_with_replacement,product
from random import Random


def plus(A,B):
    return {x+y for x in A for y in B}


def full(A,B):
    return set(range(A,B+1))


def data(N,S):
    tests=[(a,b,b-a+1-2*len(S&full(a,b)))
           for a in range(N+1) for b in range(a,N+1)]
    deficit=max(0,max(x[2] for x in tests))
    empty=max([0]+[b-a+1 for a,b,c in tests if c==b-a+1])
    return N,S,deficit,empty


def eroded(menus,stats):
    # Work with zero nominal lower ends after translation.
    names,sets,losses,holes=zip(*menus)
    r=sum(holes)
    N=sum(names)
    original={0}
    for S in sets:
        original=plus(original,S)
    stats['sums']+=1
    for a in range(N+1):
        for b in range(a,N+1):
            stats['windows']+=1
            if a+r>b-r:
                continue
            # Distributed spans followed by lower offsets.
            length=b-a-2*r
            left=a+r
            attained={0}
            unrestricted={0}
            for L,S,u,h in menus:
                w=min(length,L)
                length-=w
                v=min(left,L-w)
                left-=v
                assigned=S&full(v,v+w)
                enlarged=full(max(0,v-h),min(L,v+w+h))&S
                assert enlarged
                assert 2*(len(enlarged)-1)>=w-u-1
                unrestricted=plus(unrestricted,assigned)
                attained=plus(attained,enlarged)
            assert length==left==0
            assert attained<=original&full(a,b)
            assert 2*(len(attained)-1)>=b-a-2*r-sum(losses)-len(sets)
            stats['restored']+=not unrestricted
            stats['eroded']+=1


def sums():
    examples=[]
    for N in range(6):
        for w in range(1,1<<(N+1)):
            examples.append(data(N,{x for x in range(N+1) if (w>>x)&1}))
    stats=Counter()
    for aa in combinations_with_replacement(examples,2):
        eroded(aa,stats)
    rng=Random(833)
    for i in range(1750):
        eroded(rng.choices(examples,k=rng.randrange(3,9)),stats)
    assert stats["restored"]
    print("Price interval allocation",dict(sorted(stats.items())),flush=True)


def parity_bridge():
    cases=0
    for n in range(2,10):
        A=set(range(0,4*n+1,2))
        for w in range(1,1<<(n+1)):
            B={x for x in range(n+1) if (w>>x)&1}
            S=plus(A,B)
            if len({x%2 for x in B})==2:
                assert full(n,4*n)<=S
            else:
                assert len({x%2 for x in S})==1
            cases+=1
    print("Short mixed menu added to an even progression",cases)


def step_and_window():
    # k consecutive positions, common dyadic D in the nominal interval
    checked=0
    for l in range(1,150):
        for u in range(2*l+1,500):
            excess=u-2*l
            D=1
            while 4*D<4*l+excess:
                D*=2
            assert 4*(D-l)>=excess and 2*(u-D)>excess
            checked+=1
    print("Dyadic interior placements",checked)
    checks=0
    for n in range(1,15):
        masks=[(sum(1<<j for j in range(i,i+b)),b)
               for i in range(n) for b in range(1,n-i+1)]
        for w in range(1<<n):
            loss={b:0 for b in range(1,n+1)}
            for mask,b in masks:
                loss[b]=max(loss[b],b-2*(mask&w).bit_count())
            worst=max(loss.values())
            for b in range(1,n+1,2):
                assert worst<=(n//b)*loss[b]+b-1
                checks+=1
    print("Single moving size to all windows",checks)


def counterexamples():
    # Control: at fixed relative radius half on the WHOLE shifted
    # interval does not imply the local count used in the proof.
    for k in range(6,15):
        D=1<<k
        A=full(D+1,D+D//4)
        I=full(D-D//4+1,D+D//4)
        assert len(I)==2*len(A)
        assert max(A)*2+D//8<4*D and min(A)*2>2*D
    # The ordered guard formula including an extra cost.
    q=0
    for p,x,u in product((64,128,256),range(10),range(7)):
        for a in range(p-16,p+17):
            B=a+u-x
            C=2*p-a-u-x
            assert B+C==2*(p-x)
            q+=1
    print("Single-count negative controls",9,"guard equalities",q)


if __name__=="__main__":
    assert __debug__
    sums()
    parity_bridge()
    step_and_window()
    counterexamples()
