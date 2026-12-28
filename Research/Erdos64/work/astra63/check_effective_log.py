"""Finite checks of arithmetic in effective_log_price.md.

Run with python -B check_effective_log.py. All comparisons use integers.
The very large powers in the width bound remain symbolic. These checks
do not test the graph structure, or claim any exhaustive graph cutoff.
"""
from itertools import product


def cl(n):
    """Ceiling of the binary logarithm of a positive integer."""
    assert n >= 1
    return (n-1).bit_length()


def band_inequalities():
    # D is the preceding power, l=D-r is the sum of link lows,
    # and m is the number of links. Their total width is l+m.
    valid = blocked = single = 0
    for h in range(1,33):
        D = 1 << cl(256*h)
        for m in (1,2,3,5,10):
            for r in range(1,h):
                l = D-r
                width = l+m
                assert width > 100*h
                for d in range(r+1,h+1):
                    if 2*l+m+d >= 2*D: continue
                    assert D < l+d and 2*l+m+d < 2*D
                    for y in range(d,2*h+1):
                        # y can be either a weighted maximum or
                        # a separate, genuine physical lift.
                        assert l+y <= 2*l+m+d
                        if 2*l+m+y >= 2*D:
                            assert l+y <= 2*D <= 2*l+m+y
                            blocked += 1
                        else:
                            assert 2*r >= y+m+1 and r < d
                            valid += 1
                            if m==1:
                                assert y < 2*d-2
                                single += 1
    assert valid and blocked and single
    return valid, blocked, single


def local_inequalities():
    count=0
    for b,R in product((4,5,9,37,129,1<<32),(1,2,17,1001)):
        c=1000*R
        D=c*b
        for i in (1,2,3,10,89):
            cap=D**i
            assert D*cap > 100*b*cap
            # Check the polynomial prefix packing, using the
            # band exponent i in place of J+1.
            assert b*b+2*b*cap <= D**(i+2)
            for prefix in (0, 1, cap, 2*b*cap):
                S=b*b+prefix
                new=c*S+1
                assert new > 100*(2*S)
                assert 4*R*prefix <= new
                assert new > 2*R*b
                assert b*b+2*prefix <= 2*S
                # If the next width is admissible in (4).
                assert S+c*S == (1+c)*S
                count+=1
    return count


def harmonic_and_log():
    checks=0
    for u in (1,2,3,7,13):
        d=10000*u
        T=1 << (2*d)
        J=16*d*T
        # The 2d dyadic groups after term one each pay >=1/2.
        assert T.bit_length()-1 == 2*d and 2+2*d > 2*d
        # Compare coefficients of b after clearing denominators.
        assert 2100*u*(4*T*d + J) <= J*d
        for R in (1,2,3,17,100000,1<<100):
            c=1000*R
            r=cl(1+c)
            Lambda=100*(r+1)*(J+6300*T+10)
            # In log(2+P), separate the constant and log_2(b)
            # coefficients after removing 9*r*b/u. No floating point.
            assert 4*R <= 1<<r
            C0=41+2*r+9*(J+3)*r+9*6300*T*r
            C1=18+9*(J+3)
            assert C0 <= Lambda and C1 <= Lambda
            for b in (4,11,10000,T,3*T+1):
                assert 2100*u*(4*T*b*d+b*J) <= b*J*d
                assert c*b <= (1<<r)*b
                checks += 1
    return checks


def height():
    tests=0
    for t in (1,2,3,4,7,16,31,64,10000,(1<<128)+1):
        D=1<<cl(32*t*t)
        assert 32*t*t <= D < 64*t*t
        assert 2*(D-4*t)<128*t*t
        assert D-4*t > t
        # Enumerate extreme box corners for both overshoots,
        # the deleted advance and two cap prices. The base and
        # the dyadic shortfall are affine in these five inputs.
        for gap in (1,2):
            for x,y,u,b,a in product((0,t-1),(0,t-1),(1,t),(1,t),(1,t)):
                step=gap*(D-4*t)+y-x
                base=b+step-u+a
                delta=gap*D-base
                assert 0<delta<=11*t
                available=(step+t-1)//t-1
                assert available >= 32*t-6
                assert delta <= available-1
                tests+=1
        for oi,oj,ai,aj,u in product((0,1),repeat=5):
            bi=(u-ai)%2
            if (oi+ai)%2 == (oj+aj)%2:
                assert (bi+oj-oi-u+aj)%2==0
    for m in range(1,180):
        for ones in range(m+1):
            assert ones//2 + (m-ones) >= m//2
    return tests


def prices():
    tests=0
    assert 2048*129**3 <= 2**40
    for R,b,W in product((1,2,13,42,10**8),(4,7,32,19**15),(1,2,399,1<<200)):
        s=4*R
        t=b*b*W
        H=128*t*t
        A=(H+1)*t
        assert A<=129*t**3
        v=cl(s*(A+3))
        K=8+4*s*(v+1+cl(4*s))
        assert K<=128*s*s*A
        P=(1<<40)*s*s*t**9
        assert A*K*(8*A+8)<=2048*s*s*A**3<=P
        # Independent upper bound on the exceptional count in an
        # antichain. For k>K its doubled count must be <k.
        for k in (1,K//2,K,K+1,2*K,K*K,1<<600):
            qbar=1+s*cl(s*(A*k+3))
            assert qbar <= 1+s*(v+cl(k))
            assert k<=K or k>2*qbar
            tests+=1
    return tests


if __name__ == '__main__':
    if not __debug__: raise SystemExit('Run with assertions enabled')
    print('band tests valid, blocked, valid single',band_inequalities())
    print('local width and sum checks',local_inequalities())
    print('harmonic and log checks',harmonic_and_log())
    print('height box corners',height())
    print('antichain and price checks',prices())
