"""Check both dyadic barriers on synthetic suffix and contact menus."""
from itertools import product
from random import Random

assert __debug__


def safe(P,m,E,l,d):
    low = 2*P*(m+1)+E+l
    high = 2*P*(m+2)+E-d
    assert low <= high
    return (1<<(low-1).bit_length()) > high


def local():
    P = 256
    tested = broad = 0
    for H in range(1,13):
        specs = ((1, H+1-2*P, 2*P-5*H, "lower"),
                 (2, 2-2*H, 2*P-3*H, "upper"),
                 (2, 2-2*H, 2*P-2*H-1, "upper"),
                 (6, -6*H, 5*H-1, "upper"),
                 (7, -3*H+1, 10*H, "lower"))
        for m, a, b, test in specs:
            for l in range(-H,H+1):
                for d in range(1,H+1):
                    for E in range(a,b+1):
                        if safe(P,m,E,l,d):
                            if test == "lower":
                                assert E > -H
                            else:
                                assert E < H
                            broad += 1
                        tested += 1
    print("hard barrier rows", tested, "avoiding", broad)


def chain():
    rng = Random(64385)
    good, checked, nonconstant = 0, 0, 0
    P = 1<<24
    for n in (3,4,5,6,7,8,14,15,16,23,30,31,32,63,64,126):
        m = (1<<((n+1).bit_length()-1))-1
        assert 3 <= m <= n <= 2*m
        # Uniform arm collars. Terminal low s-x>0, upper error delta+X.
        a,k,s,x,delta = 2,18,4,1,8
        assert 2*s+delta <= k
        H = 4*(a+k+1)
        l,d = 2*s-2*x,2*delta+2*x
        for it in range(80):
            low = [0]*n
            high = [0]*n
            z = [0]*(n-1)
            for _ in range(rng.randint(1,n+1)):
                j = rng.randrange(n)
                low[j] -= rng.randrange(3)
                high[j] += rng.randrange(6)
                if j<n-1:
                    z[j] += rng.randrange(3)
            passed = True
            for i in range(n):
                L = U = 0
                for j in range(i,n):
                    L += low[j]
                    U += high[j]+(z[j-1] if j>i else 0)
                    passed &= safe(P,j-i+1,L,l,d) and safe(P,j-i+1,U,l,d)
                if not passed:break
            checked += 1
            if not passed:continue
            good += 1
            widths = sum(high)-sum(low)+sum(z)
            assert widths < 11*H
            nonconstant += widths>0
            for f in (0,n-m):
                assert sum(low[f:f+m]) > -H
                assert sum(high[f:f+m])+sum(z[f:f+m-1]) < 4*H
    assert 0 < nonconstant <= good < checked
    print("contact chains", checked, "passing endpoint tests", good,
          "nonconstant survivors", nonconstant)


if __name__ == "__main__":
    local()
    chain()
    print("Synthetic arithmetic only. No physical realization claim.")
