"""Signed end arithmetic in the finite regimes of two_bounded_ends."""
from math import gcd

roles=hits=tests=0
for p in range(2,1025):
    g=2*p
    r=p&-p
    orbit=set()
    a=(2*r)%g
    while a not in orbit:
        orbit.add(a)
        a=2*a%g
    for Q in [1<<e for e in range(2,17)]:
        assert 1+1+(Q-2)==Q
        assert (p+(p-1+2+Q-1))%g==Q%g
        assert ((p-1+2+Q-1))%g==(p+Q)%g
        roles+=1
    if r==p:
        for p2 in range(2,2049):
            gg=gcd(g,p2-p)
            assert gg&(gg-1)==0
            assert 2*p2%gg==0
            tests+=1
    for i in range(1,14):
        for j in range(1,14):
            q1,q2=1<<i,1<<j
            if r<=4 or p==8 or max(q1,q2)>=r or q1==q2==r//2:
                ok=(2*q1%g in orbit or 2*q2%g in orbit or (p+q1+q2)%g in orbit)
                assert ok or (r==p and min(q1,q2)==2)
                hits+=1

print("Shifted terminal roles",roles)
print("Power-pair charge tests",hits)
print("Mixed modulus at a two-edge arm",tests)
