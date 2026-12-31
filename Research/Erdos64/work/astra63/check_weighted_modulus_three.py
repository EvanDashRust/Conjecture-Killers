"""Arithmetic controls only. Does not certify physical path availability."""
from math import gcd
from itertools import product

def residue_tests():
    same=bare=0
    for H in range(3,60):
        d=H//gcd(H,2)
        if d&(d-1)==0:continue
        for p in (d,2*d):
            for i in range(1,p):
                m=[2*i,2*p-2*i,2*p]
                for s in range(H):
                    hit=any((2*s-t)%H==0 for t in m)
                    assert hit==(s%d in {0,i%d,-i%d})
                    if d==3 and i%3:assert hit
                    same+=1
                    if H in (3,6) and i%3:
                        assert {(2*s+t)%H for t in m}=={0,2%H,4%H}
                        bare+=1
    return same,bare

def pairing():
    count=0
    for H in (3,5,6,7,9,10,11,12):
        for mask in range(1,2**H):
            C={s for s in range(H) if (mask>>s)&1}
            sums={(x+y)%H for x in C for y in C}
            for i in range(1,H):
                U={(x+y)%H for x in C for y in (i,-i)}
                witness=bool(sums & {0,2*i%H,-2*i%H})
                assert witness==bool(U&{-x%H for x in U})
                if not witness:
                    assert len(U)<=(H-1)//2
                count+=1
    return count

def donors():
    count=0
    for v in range(3,15):
        for S in range(4,25):
            for leads in range(0,S+1):
                for total in range(2*S,v*S+1):
                    discount=total-leads
                    assert S<=discount<=v*S
                    count+=1
    return count

if __name__=="__main__":
    print("one-discount and bare checks",*residue_tests())
    print("two-discount cases",pairing())
    print("donor interlock checks",donors())
