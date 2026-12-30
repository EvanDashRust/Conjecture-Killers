"""Residue controls for signed powers at prices 8 and 4 mod 8."""
from itertools import product
from math import gcd

def verify():
    total = 0
    signs = [(1<<d, rev) for d in range(1, 15) for rev in (0,1) if d>1 or not rev]
    for p in [8, *range(4, 2048, 8)]:
        g = 2*p
        periods = {pow(2, j, g) for j in range(16, g+16)}
        for ((q,revx),(r,revy)) in product(signs, repeat=2):
            c1,c2 = q+p*revx,r+p*revy
            opposite = (revx==revy)
            assert (c1+c2+opposite*p - (q+r+p)) % g == 0
            assert (2*c1-2*q)%g == (2*c2-2*r)%g == 0
            if not (p==8 and min(q,r)==2):
                assert any(a%g in periods for a in (2*c1, 2*c2, c1+c2+opposite*p))
            total += 1
    print("signed power pairs:",total)
    total = 0
    for j in range(1,17):
        p = 2**j
        for other in range(1,4097):
            g=gcd(2*p,other-p)
            assert g&(g-1)==0 and 2*other%g==0
            total += 1
    print("actual-two crossing tests:",total)

if __name__ == "__main__":
    verify()
