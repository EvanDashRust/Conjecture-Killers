"""Look for strictly stronger second-level two-pole constructions at a specified raw spectrum."""
from itertools import combinations, combinations_with_replacement
from functools import cache
import argparse
from joint_ring_barrier import small_pads

PADS={tuple(sorted(s)) for _,_,s in small_pads()}


def add(a,b):
    return tuple(sorted({x+y for x in a for y in b}))


def hit(vals,h):
    return any(x+h>=4 and (x+h)&(x+h-1)==0 for x in vals)


def test(raw):
    a,b=raw[0],raw[-1]
    if b<2*a+1:return
    A=tuple(x+1 for x in raw)
    sums=[(0,)]
    residual=[]
    for p in range(1,13):
        sums.append(add(sums[-1],A));s=sums[-1]
        if any(not hit(s,q-p) for q in range(p+2)):return
        if not hit(s,2):
            if p%2==0:return
            residual.append(p)
        if len(s)==s[-1]-s[0]+1 and s[-1]-s[0]>=max(y-x for x,y in zip(A,A[1:]))-1:break
    else:return
    if not residual:return
    if any(not hit(add(raw,pad),q) for pad in PADS for q in range(3)):return
    for p in residual:
        for k in range(p//2+1):
            B=tuple(sorted({x+2 for x in sums[k]+sums[p-k]}))
            for n in range(2,9):
                for n_b in range(1,n+1):
                    bs=(0,)
                    for vals in [A]*(n-n_b)+[B]*n_b:bs=add(bs,vals)
                    for q in range(n+2):
                        if not hit(bs,q-n):return dict(S=raw,p=p,k=k,closed_poles=n,composites=n_b,q=q)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('max_length',type=int);args=parser.parse_args()
    for lo in range(2,args.max_length//2+1):
        for hi in range(2*lo+1,args.max_length+1):
            for w in range(2,min(10,hi-lo)):
                for mids in combinations(range(lo+2,hi-1),w-2):
                    raw=tuple(sorted({lo,lo+1,*mids,hi-1,hi}))
                    winner=test(raw)
                    if winner:
                        print(winner);raise SystemExit
