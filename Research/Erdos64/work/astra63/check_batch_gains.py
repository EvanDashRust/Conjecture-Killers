"""Finite exercises for batch_gains.md and folded_t3_count.md."""
from itertools import combinations,product
from random import Random
from math import gcd


def add(a,b):
    return {x+y for x in a for y in b}


def steps(s):
    return gcd(*(x-min(s) for x in s))


def batches():
    count=0
    for r in (4,8,12):
        for data in combinations(range(1,15),r):
            # translates and odd/even homogeneous lists
            for parity in [0,1]:
                g=[2*x+parity for x in data]
                sums=[{0}] + [set() for i in range(r//2)]
                for v in g:
                    for j in range(r//2,0,-1):
                        sums[j] |= {a+v for a in sums[j-1]}
                Z=sums[-1]
                assert len(Z)>=r*r//4+1 and all(x%2==0 for x in Z)
                assert max(Z)-min(Z)<=(max(g)-min(g))*r//2
                for extra in [{0,2,8},{0,-3,7},{0,1}]:
                    W=add(Z,extra)
                    d=steps(W)
                    assert d in (1,2) and len(W)>=len(Z)
                    if d==2:assert all(x%2==0 for x in W)
                    count+=1
    print('normalized batches',count)


def examples():
    rng=Random(645262)
    for d in [1,2]:
        for _ in range(50):
            r=8
            all_sums={0}
            slopes=[]
            # Small distinct gains in one parity interval, plus local mask.
            for j in range(12):
                x=rng.sample(range(10,32,2),r)
                fixed={sum(Y) for Y in combinations(x,r//2)}
                extra={0,d,4*d}
                slopes.append(add(fixed,extra))
            for step in slopes:
                all_sums=add(all_sums,step)
            same=longest=0
            for j in range(min(all_sums),max(all_sums)+1,d):
                same=(same+1 if j in all_sums else 0)
                longest=max(same,longest)
            assert longest>=r*r//4*len(slopes)
    print('explicit sumsets',100)


def geometry():
    rng=Random(645264)
    count=0
    for j in range(300):
        D=1<<rng.randrange(14,20)
        x=sorted(rng.sample(range(D//128),40))
        y=sorted(rng.sample(range(8*D,8*D+D//128),40),reverse=True)
        p=[rng.randint(D//2,2*D-1) for i in range(40)]
        vals=set()
        g0=2*D
        for i in range(0,40,2):
            a=i+1
            # Prescribe a common proper gain to test the signature.
            p[a]=g0-p[i]-(y[i]-y[a])+(x[a]-x[i])
            if not D//2<=p[a]<2*D:continue
            g=p[i]+p[a]+(y[i]-y[a])-(x[a]-x[i])
            s=y[i]-x[i]-p[i]+y[a]-x[a]-p[a]
            assert g==g0 and s==2*(y[i]-x[a])-g
            assert s not in vals
            vals.add(s)
            count+=1
    print('distinct repeated-gain signatures',count)

def estimates():
    count=0
    for L,w in product([128,200,256,300,4096,10000],[41,97,1024,65537,10**10]):
        D=L**190
        n=D//L**12
        T=(D*D+L**25-1)//L**25
        N=n//(30*L)
        assert (n-1)*(D//2-1)>T*w
        r=4*((L**30+3)//4)
        k=(4096*D+r*r-1)//(r*r)
        m=r*r//4
        assert k>2*((16*D-2)//(m-2)+1)
        assert k*(m-1)>200*D
        left=2*(14*r+1)*r*(D//L**110)
        assert N//2-left>=2*k*r
        assert N-k*(r+1)>=N//2
        assert k*(r+1)*13*D<T-D
        assert D*N//8>2*(w+1)*T
        for leads in range(3):
            for join in (2,w):
                S=1+join*T-leads
                for extra in (1,4*D):
                    delta=S-extra
                    assert T//2<=delta<=(w+1)*T
                    power=1<<(delta+1).bit_length()
                    price=power-delta
                    for z in [D//128,0]:
                        assert 2*price+z+(2*delta-z)==2*power
                    count+=1
    print('finite leading-cost checks',count)


if __name__=='__main__':
    batches()
    examples()
    geometry()
    estimates()
