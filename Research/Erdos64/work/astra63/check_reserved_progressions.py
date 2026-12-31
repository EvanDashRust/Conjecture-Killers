"""Exponent budgets and exact modular coverage for reserved_progressions."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random

C=Counter()
for i in range(1,501):
    b=F(i,20000)
    lam=10*b
    xi=b/5000
    m=1-xi
    g=1-b
    U=1-b/30
    count=b/100
    W=1-18*xi
    small=1-b/50
    assert count+U < small < W < m
    assert b/2+g < U
    assert max(1-lam+2*b,1-3*b+2*b)<small
    # Two aggregate bounds.
    one=(2+small)/3
    Q=b/300
    many=1-b/600
    assert max(1-Q,one+Q,2*b+1-3*b)<many
    assert (many+2)/3 < m
    # Both sources of equal prices.
    loc=b/2-4*(1-U)
    assert loc/2==11*b/60 and loc/2>b/8
    total=many-2*b
    assert total>1-3*b
    assert total-(1-3*b)>b/8
    exterior=1-lam/2+8*xi
    assert exterior < 1-3*b and count+exterior<m
    assert count+b/12 < b/8
    C["parameter sets"]+=1

R=Random(8942)
for t in range(4000):
    d=R.randrange(2,140)
    A={0}
    for i in range(R.randint(1,7)):
        step=R.randint(1,d)
        k=R.randint(1,6)
        A={a+j*step for a in A for j in range(k+1)}
    K=4*(max(A)//d+2)
    resid={a%d for a in A}
    targets={a+j*d for a in A for j in range(K+1)}
    full=len(resid)==d
    assert full == all(j in targets for j in range(max(A),K*d+1))
    C["full" if full else "miss"]+=1

# A component with two crossed paths. Re-pair into one new cycle, reserve it,
# and choose the next two path lengths independently with the new pairing fixed.
for _ in range(500):
    d,e=R.sample(range(2,13),2)
    a,b,c,f=[R.randint(1,5) for j in range(4)]
    def join(u,v,t,label):
        return [u]+[(label,j) for j in range(t-1)]+[v]
    for j,k in product(range(5),repeat=2):
        E=[join(0,2,a+j*d,"a"),join(2,1,b,"b"),
           join(1,3,c,"c"),join(3,0,f+k*e,"f")]
        assert all(E[i][-1]==E[(i+1)%4][0] for i in range(4))
        word=sum((p[:-1] for p in E),[])
        assert len(set(word))==len(word)==a+b+c+f+j*d+k*e
        C["real cycles"]+=1
for k,v in sorted(C.items()):
    print(k,v)
