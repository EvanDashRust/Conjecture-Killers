"""Finite controls for all-span occupancy. No formal proof or search for a witness."""
from itertools import product, combinations
from collections import Counter
from random import Random
from math import gcd
rng=Random(691)
assert __debug__


def coloring(q,p):
    col=[None]*q
    for i in range(q):
        if col[i] is not None:continue
        v=i
        while col[v] is None:
            avail=set(range(3))-{col[(v-p)%q],col[(v+p)%q]}
            col[v]=min(avail);v=(v+p)%q
    assert all(col[i]!=col[(i+p)%q] for i in range(q))
    return col


def residue_checks():
    N=0
    for g in range(7,151):
        q=g//gcd(2,g)
        for p in (1,2):
            col=coloring(q,p)
            for a in range(q):
                b=a+2*g+p
                for k in range(1,4):
                    c=b-k*q
                    if c<=a:continue
                    d=c+2*g+p
                    assert a<c<b<d and (2*(b-c))%g==0
                    assert col[a%q]!=col[c%q]
                    rev=(c-a)+(d-b)-2*p
                    assert rev%g==0
                    N+=1
    return N


def skip_checks():
    count=0
    for _ in range(10000):
        X=sorted(rng.sample(range(1,500),3))
        Y=sorted(rng.sample(range(1,500),3), reverse=bool(rng.randrange(2)))
        p=rng.choices([1,2],k=3)
        v=[p[i]+p[j]+abs(X[j]-X[i])-abs(Y[j]-Y[i])
           for i,j in [(0,1),(1,2),(0,2)]]
        assert v[0]+v[1]-v[2]==2*p[1]
        h=rng.randrange(499,750)
        assert gcd(h,*(h-u for u in v)) in [1,2,4]
        # Swapping the target order keeps both disjoint original strand ends.
        for i,j in combinations(range(3),2):
            xlo,xhi=X[i],X[j]
            ylo,yhi=sorted([Y[i],Y[j]])
            A=[('x',0),('x',501)]
            M=list(range(xlo,xhi+1))
            if Y[i]>Y[j]:M.reverse()
            B=[('y',0),('y',ylo)]+[('x',u) for u in M]+[('y',yhi),('y',501)]
            assert set(A).isdisjoint(B) and len(set(B))==len(B)
        count+=1
    return count


def local_endpoint_checks():
    checks=0
    for g in [11,12,15,16,31,64,125]:
        q=g//gcd(g,2)
        for _ in range(70):
            E=[]
            for j in range(240):
                a=rng.randrange(30*g)
                b=a+rng.randrange(1,7)*g+rng.choice([1,2])
                if (a,b) in E:continue
                if all((not (a<c<b<d or c<a<d<b)) or
                       (min(b,d)-max(a,c))%q==0 for c,d in E):
                    E.append((a,b))
            for a,b in E:
                I=[(c,d) for c,d in E if a<=c<d<=b]
                assert g*len(I)<=18*(b-a)
                X={z for c,d in E for z in (c,d) if a<=z<=b}
                assert g*len(X)<=45*(b-a)
                checks+=1
    # A gap not itself one of the tested intervals can contain many
    # nested endpoints without a bound proportional to gap/g.
    g=100
    E=[(-g*j+j-1,j) for j in range(1,g)]
    assert all((b-a)%g==1 for a,b in E)
    assert all(c<a<b<d for (a,b),(c,d) in zip(E,E[1:]))
    return checks


def two_images():
    for B in [4,8,16,32,64]:
        U=B*8
        for c,d in product((1,2,4,B),repeat=2):
            for j in range(1,U+1):
                if {c,U-c}&{j+d,j+U-d}:
                    assert j+c+d in [U,2*max(c,d)] and j+c+d>=4


if __name__=="__main__":
    print("interlacing color checks",residue_checks())
    print("one-skip layouts",skip_checks())
    print("localized endpoint windows",local_endpoint_checks())
    two_images()
    print("arbitrary-subinterval negative control OK")
    print("OK. No comparison assumptions checked by enumeration.")
