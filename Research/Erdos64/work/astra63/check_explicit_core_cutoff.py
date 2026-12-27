"""Arithmetic control for explicit_core_cutoff.md, no graph search.

Evaluate the limiting endpoint of the displayed normalized bounds with
integers and rationals. Large n is replaced by n0 = R^1000 when all
expressions have already been weakened to polynomials in R. The actual
2^(2^64) need never be allocated. Monotonicity when L increases, and
the graph constructions, are separate written arguments.
"""
from fractions import Fraction as F


def main():
    ell = 64
    L = 1 << ell
    R = 200 * L
    n0 = R ** 1000
    a = F(1, 2 ** 72)
    assert a * 200 * (L+1) <= 1
    assert R > 2 ** 71
    assert L-2 > 1000*(ell+8)
    assert 2**8427 > 16854**600
    assert 2**2451 < 4902**200 and 2**2452 >= 4904**200
    assert 2**3876 < 7752**300 and 2**3877 >= 7754**300
    assert 2**5355 > 10710**400
    assert 20000 > 800*17  # log_2(120000) < 17
    assert 1-20000*a > F(1,2)
    assert F(20000,400000*ell) < F(1,2)
    assert 2**32 > 4*200000*ell
    q = R**325
    assert (1+q).bit_length() <= 700*ell
    assert (20*R**2*(1+q*q+L**400)+q).bit_length() < L//4
    assert 1405*(2**32)*ell < L//4
    assert L**400*(20*R**2+2)+q < L**403
    assert 600000*ell*q < L**400
    assert 8000*ell < L//2
    assert 1+400000*a*ell <= 500000*ell
    # 30888 q^2 + e <= 2^(L/2+1) < n/(10^9 ell).
    assert (30888*q*q).bit_length() < L//2
    assert L//2+1+(10**9*ell).bit_length() < L-2
    assert 30889*1000 <= 31000*999
    assert 31000*10**6 < 4*10**10
    assert 4*10**10*ell < R**2
    assert F(16*10**8*ell,L)+62000*a < F(1,1000)
    assert (4*10**13*ell).bit_length()+L//2 < L-2
    assert R**998 > 24*R**2*R**995
    assert 2811*q*q < R**651 and 4*2811**3*q < R**326
    assert R**995-1-2811*q*q > R**10*(4*2811**3*q)
    assert R**10 > 6*(3*R**2+1)+1
    assert 2**5618*(R**40+8433)*R**14 < n0
    print("PASS slope, core charge, light exceptions, anchors, records, power interval")

    M = 3*R**2
    assert 8*M*(M+1)+4*(M+1) < n0
    assert (M+1)*R**490+M*R**980 < n0//2
    assert 12*(M+1) < R**490
    assert 2+(40*R**2).bit_length() < R//4
    assert 4*R**323*(R//4) < R**325
    assert 64*R**6*R**320 < n0
    assert R**325+8*R**313 < n0//2
    assert 4*R**2*(R**10+1) < R**14
    assert 4*R**2*(5616+1) < R**490-1
    assert R**40 * 512*R**4 < R**490
    A = 500*R**2
    assert 3*R**14*A**2 < 10**6 * R**18
    assert 2*10**6 * R**22*A**2 < 10**12*R**26
    assert 2*R**8*A**3 < 10**9*R**14
    assert (250000*R**5+2)*20*R**2 < R**8
    assert (200*R**3+1)*20*R**2 < R**8
    assert 2*R**8*A**3 < R**40
    print("PASS skeleton, stabilization and all flow costs")

    assert R**344+R**10+2 < n0//2
    assert R**440+R**10+10**6*R**348 < 2*R**440
    assert 2*R**440*256*R**4 < n0
    assert 16*R**112*R**110 < R**240-R**110
    assert 16*R**132 < R**200//2
    assert 8*R**312+16*R**132 < 10*R**312
    assert R**330-8*R**313 > R**4
    assert 2+(R**8).bit_length() < R
    assert 3*R**51+2 < R**110
    assert (10**9*R**14+R**8+300*R**3)*R**51 + 10**12*R**26 < 10**10*R**65
    assert 10**10*R**65+R**10+R**310 < 2*R**310
    assert (2*R**8+2)*R**10 < 3*R**18 < R**42
    assert (10**9*R**14+1000*R**3)*3*R**18+10**12*R**26 < 10**10*R**32
    assert 10**10*(R**32+R**65)+R**10 < R**80
    assert R**40-10**10*R**32-R**6 > R**12
    print("PASS protected endpoints, reserves, changes and short layout")

    k = n0//R**10
    assert k*R**5+R**80+2*R**200 < 2*n0//R**5
    assert 2*256 < R
    assert k > 10*R**312
    assert 400*R**8+R**80 < R**130
    assert 16*R**2+1+2*(300*R**3+1) < 700*R**3
    assert 700*R**8 < R**5*(R**5-1)
    assert 2*k*1024*R**4 < n0
    assert R**80+2*R**200+600*R**3 < n0//R**14
    assert 4*64 < R**2
    assert 600*R**3 < R**6
    print("PASS large trees, separate pruning and final exact correction")
    print("Arithmetic only. K=2^(2^64), epsilon=2^-72, no enumeration of graphs.")


if __name__ == "__main__":
    main()
