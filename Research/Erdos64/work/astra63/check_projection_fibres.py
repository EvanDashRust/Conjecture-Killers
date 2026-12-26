"""Numerical consequences of the incidence-fibre inequalities.

The graph implications and the separate input bounds on M3 and N are in
projection_fibres.md. These tests count numerical profiles, not graphs.
"""
from itertools import product
from math import comb
from sys import version_info


def separated(k,q):
    """Most unequal pairs among k letters from an alphabet of size q."""
    a,b=divmod(k,q)
    return comb(k,2)-q*comb(a,2)-a*b


def certificate(A,B,M=36,N=39):
    """Columns A, rows B. The three entries are degrees 1,2,3."""
    _,u2,c=A
    _,v2,v3=B
    v=sum(B)
    r=v-c
    def capacity(t,k):
        return (comb(k,2)*M <= (c+t)*separated(k,2) and
                comb(k,2)*(3*M-2) <= 2*(v2*separated(k,2)+v3*separated(k,4)))
    for t in range(u2+1):
        number=(v+t+1)*(1<<(c+t))
        targets=1<<(v+t)
        k=(number+targets-1)//targets
        for j in range(2,k+1):
            if not capacity(t,j):
                return False
        # Equality at an even, non-power size cannot hold at every output.
        if (k>=2 and k%2==0 and k&(k-1) and number==k*targets
                and comb(k,2)*M==(c+t)*separated(k,2)):
            return False
    if 2*v+1<3*N:
        # No dependency and no zero label. Real and virtual labels are
        # nonzero, but repetitions still have to pass the distance test.
        if r<0:
            return False
        colours=(1<<r)-1
        size=1
        while size<v+u2 and capacity(u2,size+1):
            size+=1
        if v+u2>size*colours:
            return False
        if 2*v<3*M and v+u2-v2>size*(colours-v2):
            return False
    return True


def profiles(n,b,cubic):
    # u<=v. Crossing deficits add to 2b in the cubic case and 2b+2
    # with two original bivalents. Each side's leaf count is relaxed.
    defects=0 if cubic else 2
    for u in range(1,n//2+1):
        v=n-u
        for l in range(defects+1):
            for j in range(defects+1-l):
                x=(2*b+defects-3*(v-u))//2
                y=2*b+defects-x
                A=(l,x-2*l,u-x+l)
                B=(j,y-2*j,v-y+j)
                if min(A+B)<0:
                    continue
                if cubic and (x%2 or y%2):
                    continue
                assert sum(A)==u and sum(B)==v
                assert sum(i*(a-d) for i,(a,d) in enumerate(zip(A,B),1))==0
                yield A,B


def limits(M,N):
    for cubic in (False,True):
        start=3*M-4
        for b in range(6 if cubic else 5):
            counts=0
            for n in range(start,4*M+32,2):
                keep=None
                for A,B in profiles(n,b,cubic):
                    if certificate(A,B,M,N) and certificate(B,A,M,N):
                        keep=(A,B)
                        break
                    counts+=1
                if keep is not None:
                    print("cubic" if cubic else "two",b,
                          "lower",n,"profiles discarded",counts)
                    break
            else:
                assert cubic and b==1 and counts==0
                print("cubic",b,"no numerical profile")


def local():
    tests=0
    for k in range(1,9):
        for q in (2,4):
            mx=0
            for word in product(range(q),repeat=k):
                count=sum(word[i]!=word[j] for i in range(k) for j in range(i))
                mx=max(mx,count)
                tests+=1
            assert mx==separated(k,q)
        assert separated(k,2)==k*k//4
        assert separated(k,4)==3*k*k//8
    for degree in (1,2,3):
        for a,b in product(range(1<<degree),repeat=2):
            if (a^b).bit_count()>=2:
                assert a>>1!=b>>1
    print("literal alphabet tests",tests)


if __name__=='__main__':
    assert __debug__
    print("Python",'.'.join(map(str,version_info[:3])))
    local()
    limits(36,39)
    print("PASS. Arithmetic checks only.")
