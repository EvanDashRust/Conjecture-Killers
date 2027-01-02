"""Local arithmetic for the all-scale turn menu alternative."""
from fractions import Fraction as F
from itertools import combinations

pairs = 0
for r in range(3,180):
    d = r//2
    for i,j in combinations(range(1,r),2):
        ci,cj = 1+(197*i)%41, 1+(113*j)%43
        xq = d+3
        pq = 3
        def signature(t,c):
            return (xq-t-c)-(pq-(r-t)-c)
        assert signature(i,ci)-signature(j,cj)==2*(j-i)
        pairs+=1
for j in range(3,400):
    g = 10**7 + j
    T = 10**11*j
    U = T//10**7
    w = T//3
    assert F(110*w,g) +20*(U+1)<F(w,20)
    assert 2 + F(4*g,g)<F(g,100)
    assert F(4*j,100)<F(j,20)
print("PASS  exterior-tip sign checks=%d  prefix margins=%d" % (pairs,397))
