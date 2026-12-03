"""Prune periodic slopes by the necessary conditions derived from the rectangle inequality."""
from math import gcd,isqrt
import sys


def mag(x,m): return min(x%m,(-x)%m)


def possible(g):
    # For m>max(6g,2^j) the small-representative proof gives |k|,|d|<64g.
    # The few smaller moduli fit under the same bound trivially.
    opts=set()
    for k in range(2,64*g):
        for d0 in range(2,64*g):
            for d in (d0,-d0):
                v=abs(k*d-1)
                for x in range(1,1+isqrt(v)):
                    if v%x:continue
                    for m in (x,v//x):
                        if m>=2*max(k,d0): opts.add((m,k))
    return sorted(opts)


def forces(g,m,k):
    n=g*m
    if n&(n-1)==0:return True
    d=pow(k,-1,m)
    for slope,inv in ((k,d),(d,k)):
        for half in (1<<s for s in range(2,n.bit_length()+1)):
            for h in range(1,min(m//2,(half-3)//g)+1):
                t=half-h*g-2
                if t>0 and t<g*mag(inv*h,m) and mag(slope*t,m)>g*h:return True
    return False


if __name__=='__main__':
    g=int(sys.argv[1]); opts=possible(g)
    rem=[(m,k) for m,k in opts if not forces(g,m,k)]
    print('candidates',len(opts),'remaining',len(rem), 'highest modulus',max(m for m,k in rem))
    print(rem)
