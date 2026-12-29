"""Exact integer checks on the exponents in absolute_circumference.md.
This does not evaluate the analytic thresholds or decide graph existence.
"""
from fractions import Fraction
from itertools import product

assert __debug__


def scale_constraints():
    # Comparisons between powers of lambda=log_2 L.
    for i in (1, 2, 3):
        w = 8 if i == 1 else 10**(18*(i-1))
        span = 10**(18*i)
        largest_F = w * 10**8
        paid_F = w * 180
        arm2_F = w * 30000
        assert w * 10**15 < span
        assert largest_F * 12000 < span  # direct and active
        assert largest_F * 900000 < span  # any tripod
        assert paid_F * 100 < span
        assert arm2_F * 500 < span
        assert largest_F * 110 * 8000 < span
        print("case", i, "w exponent", w, "largest tripod scale exponent",
              largest_F*110*8000, "span exponent",span)
    for ordered,site,pair in [(100,300,12000),(100,220,8000)]:
        assert 2*ordered<site
        assert 34*site<pair
        assert 2*36<ordered and 2*10<36 and 2*4<9<10
    assert 500 > 4*110 and 500*27000<40000000
    assert 100*150 < 24000 and 100<120
    assert 8000*110 < 900000
    assert Fraction(10*2,9)>1
    assert 2*14<30<31<32 and 2*Fraction(62,10)<14
    assert 32+Fraction(3,2)<34
    assert 2*3<110 and 34*3<110
    print("strict hierarchy and peeling comparisons passed")


def finite_steps():
    count = 0
    for B in range(4,200):
        q = (B-3)//2
        # Each independent cycle sum costs -1 per bare, >= 2k-1
        # per slot with k immediate children.
        assert 2*q-B <= -3 < 2*(q+1)-B
        for P, k in product([1,2,3,10,1000,2**139*B**78],range(1,70)):
            assert (2*k-1)*(P+2)>=k*P+k+1
            count += 1
    print("finite crossing slot tests",count)
    for L in range(3,10001):
        assert 280+156*L+5 < 1000*L
    print("ambient logarithm coefficients checked")


if __name__=="__main__":
    scale_constraints()
    finite_steps()
