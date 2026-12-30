"""Integer checks for deterministic_parallel.md.  Not a graph search."""
from fractions import Fraction as F
from math import isqrt


def ceil_log(n):
    assert n>=1
    return (n-1).bit_length()


def activation():
    n=0
    for v in [3, 8, 12, 24, 50, 100, 1000]:
        m=1<<ceil_log(100*(6*v+1))
        beta=F(1,32*m)
        xi=beta/F(2**31)
        s=ceil_log(100*32*m)
        w=F(1,2**s)
        assert w<=beta/100
        reserve=(1-xi)*(2**23-w)
        assert reserve>2**20
        assert (1+xi)*2**23-reserve<beta/4
        for b in range(1,v):
            for Q in (1,2,5,12,73,2**18,2**200):
                count=(4*Q+b)//(b+1)
                assert 1+count*(b+1)>=4*Q
                assert 1+count*v<=6*v*Q
                assert count<=4*Q+1
                n+=1
    for j in range(20,10000):
        assert 99*(3*j//2)-101*(2*j)>100-98*j
    # Tail dominated by 2^(-j/2)+2^(1-j/2).
    assert F(3,1024)/(1-F(3,4)) < F(1,10)
    print("Donor and small-ratio tests",n)


def large_parameters(t=600,v=100,C=20):
    # Demonstrate sufficient inequalities for p=2^(2^t), h=p/(log p)^C.
    # Only the exponents need to be represented.
    logp=1<<t
    logh=logp-C*t
    q=2+logp-logh
    loga_max=(q*q+3)//4+q+2
    logg_max=max(loga_max,t+1)+1
    d_min=logh-1-logg_max
    U=logp-d_min
    m=1<<ceil_log(100*(6*v+1))
    s=ceil_log(100*32*m)
    l=23
    xi_inv=32*m*2**(l+8)
    assert logh>logg_max+1
    assert logh>t+ceil_log(8*v)+1  # donor orders
    assert d_min//4>=s and d_min//2>=l
    assert d_min//4>=ceil_log(32*m)+logg_max
    assert 2*(7+U)<=d_min//2
    A=3*(isqrt(logp*U)+1)+3*U
    assert A*(100+2**(l+s+4)*(l+s)*xi_inv)*20 <= d_min//5
    print("Formal scale p=2^(2^%d), C=%d, v=%d, q=%d passes" % (t,C,v,q))


if __name__=="__main__":
    activation()
    large_parameters()
    large_parameters(1000,700,1000)
