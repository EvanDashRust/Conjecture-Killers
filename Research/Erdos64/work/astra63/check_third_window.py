"""Exact checks of the chord counting estimates in third_window.md."""
from itertools import combinations
from fractions import Fraction

def excluded(j):
    p=1<<(j-1).bit_length()
    return j==p or 3*j<2*p

def classify(a):
    m=4*a-1
    allowed=[i for i in range(2,2*a) if not excluded(i+1) and not excluded(m-i+1)]
    wanted=list(range(a+2,(3*a-5)//2+1))+[2*a-1]
    assert allowed==wanted
    seen=[0,0]
    for d in allowed:
        for e in allowed:
            if (d==2*a-1) != (e==2*a-1):continue
            for g in range(1,((a+2)//2 if d==2*a-1 else (a+13)//4)+1):
                assert 0<g<min(d,e) and g+e<m
                h=e+g-d
                if h>0:
                    seen[0]+=1
                    assert excluded(g+h+2) or excluded(m+2-g-h)
                if h<0:
                    seen[1]+=1
                    assert d-e>=4 or excluded(d-e+2)
    return m,len(allowed)-1,seen

def exact_small(a):
    m=4*a-1
    allowed=[]
    for x,y in combinations(range(m),2):
        s=y-x
        if min(s,m-s)>=2 and not excluded(s+1) and not excluded(m-s+1):
            allowed.append((x,y))
    count=0
    for A in combinations(allowed,(m-3)//2):
        if len({v for e in A for v in e})<2*len(A):continue
        count+=1
        for (a,c),(b,d) in combinations(A,2):
            if a<b<c<d and (excluded(b-a+d-c+2) or excluded(m-(b-a+d-c)+2)):break
        else:raise AssertionError(A)
    return count

if __name__=='__main__':
    for a in [3,11,43,171]: print("m, ordinary spans, pair counts",classify(a))
    print("all disjoint single-surviving m=11 matchings checked",exact_small(3))
    for k in range(3,400):
        D=4**k
        a=(D+2)//6
        m=4*a-1
        assert D==6*a-2 and 3*m==2*D+1
        assert 7*m*24>=301*(a+13)
        assert Fraction(m*(a-1),2*(a+13))+7 < (m-3)//2
    print("power rows 4^3 through 4^399 checked")
