"""Finite controls for the two stretch tests. Run python -B check_local_switch_arms.py."""

from fractions import Fraction
from itertools import product, combinations
from random import Random


def interval_overlap():
    count=positive=zero=coincident=0
    # Disjoint source intervals in increasing order, all Y axes read
    # in the direction reversing C, with coincident labels permitted.
    for a,b,c,d in product(range(17),repeat=4):
        if a>b or c>d:continue
        count+=1
        # Every record whose endpoint is in the other closed interval
        # obeys ordering versus both of the other pair's arms.
        ok=True
        for p,q in product((a,b),(c,d)):
            if (a<=q<=b or c<=p<=d) and p>q:ok=False
        if min(b,d)>max(a,c):
            positive+=1
            if a==c and b==d:coincident+=1
            assert not ok
        if ok and min(b,d)==max(a,c):zero+=1
    print("interval pairs",count,"forbidden positive overlap",positive,
          "including identical",coincident,"allowed touching",zero)


def rank_cases():
    tested=0
    # First interval J in a common bin I before K in cyclic order.
    # Every distinct rank supplies at least one contact. Ties occur
    # only between different incidence lists, not within either one.
    for U in combinations(range(11),6):
        for V in combinations(range(11),6):
            if U[3]<V[2]:continue
            tested+=1
            # U is the K list and V is the J list. Violation gives
            # two earlier V ranks and two later U ranks.
            assert V[0]<V[1]<U[4]<U[5]
    print("rank trimming conflicts",tested)


def angular():
    n=0
    for U in range(1,23):
        B=1
        while B<64*U:B*=2
        for H in range(1,31):
            R=1
            while R<16*U*(H+1):R*=2
            width=2*R//B
            for a,b in product(range(1,H+1),repeat=2):
                for diff in (R-width+1,R+width-1):
                    d=R-a-b
                    assert d>0 and abs(d-diff)*U<=diff
                    n+=1
    print("angular endpoint checks",n)


def stretch():
    rng=Random(401)
    tested=0
    for _ in range(4000):
        points=sorted(rng.sample(range(1,200),rng.randrange(3,24)))
        gaps=[rng.randrange(15) for _ in points]
        y=[]
        for n in gaps:
            y.append(n+(y[-1] if y else 0))
        U=rng.randrange(1,10)
        groups=[rng.randrange(4) for _ in points]
        intervals=[(points[j]-points[i],i,j)
                   for i,j in combinations(range(len(points)),2)
                   if groups[i]==groups[j] and y[j]-y[i]>U*(points[j]-points[i])]
        chosen=[]
        covered=set()
        for w,i,j in sorted(intervals,reverse=True):
            covered.update(range(points[i],points[j]+1))
            if all(j<a or i>b for a,b in chosen):chosen.append((i,j))
        assert len(covered)<=4*sum(points[j]-points[i] for i,j in chosen)
        assert sum(y[j]-y[i] for i,j in chosen)<=y[-1]-y[0]
        assert len(covered)*U<=4*(y[-1]-y[0])
        tested+=len(intervals)
    print("bad intervals in common-axis tests",tested)


def exponents():
    for i in range(501,1000):
        alpha=Fraction(i,1000)
        beta=Fraction(1,2)
        theta=(beta+alpha)/2
        omega=(beta+alpha)/2
        delta=(alpha-theta)/8
        assert 1-alpha<beta<theta<alpha
        assert beta+omega>1 and omega+2*delta<alpha and theta+delta<alpha
    print("weak bill exponents",499)


if __name__=="__main__":
    interval_overlap()
    rank_cases()
    angular()
    stretch()
    exponents()
