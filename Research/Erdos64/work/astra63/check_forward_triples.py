"""Check both orientations, shared physical passive turns, and the leg gcd."""
from itertools import combinations,product
from math import gcd

orders=0
for left in combinations(range(10),5):
    right=sorted(set(range(10))-set(left))
    for x,y in product((1,-1),repeat=2):
        a=left[::x]
        b=right[::y]
        good=[]
        for i,k in product((0,1,3,4),repeat=2):
            if i==k: continue
            L=range(min(a[i],a[2]),max(a[i],a[2])+1)
            R=range(min(b[2],b[k]),max(b[2],b[k])+1)
            if set(L).isdisjoint(R):
                good.append((i,k))
        assert good
        orders+=1
print("Shared passive bin orders",orders)

def odd(n):
    return n//(n&-n)

tested=0
for a,b,c in product(range(1,26),repeat=3):
    prices=[a+b,a+c,b+c]
    for extra in [a+b,4,16,32]:
        for i in range(3):
            u,v=prices[i],prices[(i+1)%3]
            g=gcd(2*u,2*v,sum(prices),extra-a-b)
            assert g==gcd(2*a,2*b,2*c,extra-a-b)
            assert 2*a%g==0 and 2*(a+b)%g==0
            if odd(extra)==1:
                assert odd(g)==1
            for q in range(1,5):
                assert ((a+b)+b+q-(a+q))%g==0
                assert (b+q-(a+b)-(a+q))%g==0
            tested+=1
print("Gcd, optional alternative, marker shifts",tested)
