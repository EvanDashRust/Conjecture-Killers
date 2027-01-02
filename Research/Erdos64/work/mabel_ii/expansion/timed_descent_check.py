"""Exact comparisons in the conditional scale selection."""
from fractions import Fraction as F
from itertools import product

tested=0
rejected=0
for c,s_num,m_num,d_num in product([6,9,69,276],range(1,11),range(40,100),range(0,6)):
    sigma=F(s_num,10)
    mu=F(m_num,100)
    d=F(d_num,2000)
    if c*d>=sigma*mu*(1-mu):
        rejected+=1
        continue
    upper=1-c*d/(sigma*mu)
    a=(upper+mu)/2
    gamma=min(F(1,4),(a-mu)/(2*(1-mu)))
    t=(a-gamma)/(1-gamma)
    assert 0<gamma<min(a,F(1,2))
    assert 0<mu<t<a<1
    assert c*d<sigma*mu*(1-a)
    assert 4*c*d<sigma
    for theta in (mu,t,(1+mu)/2,F(1)):
        loss=gamma+(a-gamma)/theta
        assert loss-a==(a-gamma)*(1/theta-1)
        assert 0<=loss-a<=(a-gamma)*(1/mu-1)
        if d==0:
            assert (loss>=1)==(theta<=t)
    tested+=1
for j in range(2,1000):
    mu=1-F(1,4*j)
    a=(1+mu)/2
    gamma=F(1,10)
    assert mu<(a-gamma)/(1-gamma)
    assert 1-mu<F(1,j) and (a-gamma)*(1/mu-1)<F(1,j)
for j in range(1,1000):
    omega=F(j,2000)
    e=(omega+F(1,2))/2
    gamma=(e+1-omega)/2
    b0=(4*e+1)/3
    b1=(2*e+2)/3
    assert omega<e<gamma<1-omega and 2*e<b0<b1<1
    assert omega/3<F(1,6)
print('Two live contacts',999)
print('Strict feasible tests',tested,'outside condition',rejected)
print('Subpower-degree scale choices',998)
