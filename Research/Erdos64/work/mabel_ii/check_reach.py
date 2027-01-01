"""Finite reach and polynomial-gain checks. No third-party packages."""
from itertools import combinations
from math import gcd
from check_deficit import cut


def s(k,b):
    q = b//(k-1)
    return b*q-(k-1)*q*(q+1)//2


def threshold(m,k,e):
    return max(m,2*s(k,m-k+e)+2*(m-k)+e)


def choices(m):
    for n in range(1,m):
        for inner in combinations(range(1,m),n):
            d = (0,)+inner+(m,)
            if gcd(*d)==1:
                yield d


def gain():
    checks = low = ties = 0
    for m in range(2,12):
        for d in choices(m):
            k = len(d)-1
            # Enumerate all nonempty integer sets in [0,11] up to translation.
            for x in range(1,1<<12,2):
                y = 0
                for i in d:
                    y |= x << i
                b = y.bit_count()-x.bit_count()
                checks+=1
                if b<m:
                    low+=1
                    assert x.bit_count()<=s(k,b)
                    ties+=x.bit_count()==s(k,b)
    print("Small-gain checks",checks,"strictly below diameter",low,"equalities",ties)
    sharp = 0
    for m in range(3,53):
        for k in range(2,m):
            d = tuple(range(k))+(m,)
            x = 1
            h = 0
            while (h+1)*(k-1)+1<m:
                y = 0
                for j in d:
                    y |= x << j
                b = y.bit_count()-x.bit_count()
                assert b==(h+1)*(k-1)+1
                assert x.bit_count()==s(k,b)
                sharp+=1
                h+=1
                x=y
    print("Extremal small-gain families",sharp)


def two_steps():
    tested = 0
    for m in range(2,35):
        for u in range(1,m):
            if gcd(m,u)>1:
                continue
            inv = pow(u,-1,m)
            lo = u*(m-1)+1
            for ell in range(lo,lo+3*m+2):
                a = (inv*ell)%m
                b = (ell-a*u)//m
                if a:
                    p = [u]*a+[m]*b
                    t = p[::-1]
                else:
                    p = [m]*b
                    t = [u]+[m]*(b-u)+[u]*(m-1)
                def interior(path):
                    v = 0
                    z = set()
                    for step in path:
                        v+=step
                        if v!=ell:
                            z.add(v)
                    assert v==ell
                    return z
                assert not (interior(p)&interior(t))
                tested+=1
    print("Two-step explicit disjoint routes",tested)


def cuts():
    tests = small = borders = 0
    for m in range(2,12):
        high = {}
        for d in choices(m):
            k = len(d)-1
            old = m*(3+(2*m+k-1)//k)
            new = threshold(m,k,k-1)
            assert new<old
            for ell in range(m+1,new+3):
                f,_,_ = cut(ell,{0},{ell},set(d))
                tests+=1
                assert f<=k
                if f<k:
                    assert ell<threshold(m,k,f), (d,ell,f,threshold(m,k,f))
                    small+=1
                    high[k] = max(high.get(k,0),ell)
                if ell>=new:
                    borders+=1
                    assert f==k
        if m>=3:
            assert high[2]==(m-1)**2
        if m>=4:
            print("m",m,"last miss above m by k",dict(sorted(high.items())))
    print("Directed cuts",tests,"cut below k",small,"beyond improved bound",borders)
    count = 0
    for m in range(3,101):
        for k in range(2,m):
            a = m-k+1
            j = (a-1+k-2)//(k-1)
            ell = m+j*a-1
            assert (j-1)*m<ell-m<j*a
            assert ell<threshold(m,k,k-1)
            count+=1
    print("Sparse lower certificates",count)


if __name__=="__main__":
    assert __debug__
    gain()
    two_steps()
    cuts()
