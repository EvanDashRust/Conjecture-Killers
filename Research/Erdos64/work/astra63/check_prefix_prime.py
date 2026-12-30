"""Controls for the two-part obstruction. No external dependencies."""
from itertools import combinations, product
from math import gcd

def power(v):
    return v > 0 and not v & (v-1)

found={}
checks=0
for c in product((1,2,4),repeat=4):
    if any(power(c[i]+c[j]+j-i) for i,j in combinations(range(4),2)):
        continue
    S={v+t*i for i,v in enumerate(c,1) for t in (-1,1)}
    if any(16-x in S for x in S):
        continue
    found[c]=sorted(S.intersection((3,5,6,7)))
    for d in (1,2,4):
        assert (8-d-1 in S) or (8-d+1 in S)
        checks+=1
print("Qualifying quadruples out of 81",len(found))
for c,T in found.items():
    print(c,T)
assert len(found)==6
print("Opposite-end tests",checks)
m=0
for k in range(3,14):
    r=1<<k
    B=set(range(2,r+r//2))
    assert len(B)-(r-1)==r//2-1
    assert sum(2*r-x in B for x in B)==r-1
    for i in range(2,5):
        assert 2*r-i>r+r//2-2
    for u in range(1,512,2):
        p=r*u
        # Recurrence for the two target residues by genuine doubling.
        orbit=set()
        a=2*r%(2*p)
        while a not in orbit:
            orbit.add(a)
            a=2*a%(2*p)
        assert (p+r)%(2*p) in orbit and (2*r)%(2*p) in orbit
        m+=1
print("Two-part and odd factor checks",m)
n=0
for p in range(8,4001,8):
    r=p&-p
    bound=4 if r==8 else r-2
    if any(gcd(d,p)>1 for d in range(3,bound+1,2)):
        continue
    for length in range(2,bound+1):
        assert power(gcd(length,p))
        n+=1
print("Eligible separating lengths",n)
