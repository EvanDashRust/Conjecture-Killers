"""Finite controls for path_rank_profiles.md, with no graph-avoidance premise needed."""
from random import Random
from itertools import combinations
from check_dyadic_slack_rank import rank,cycle_masks,union_list

rng=Random(71521)
def restrict_loss(n,E,T):
    B=(1<<len(E))-1
    return rank(n,E,B)-rank(n,E,B^T)

def conv(P,Q,N):
    R=0
    while Q:
        x=Q&-Q
        R^=P<<(x.bit_length()-1)
        Q^=x
    return R&((1<<N)-1)

def step(P,d):
    # multiplying by 1/(1+u) gives partial sums
    return (P&((1<<(d+1))-1)).bit_count()&1

def maskpath(C,subset):
    idx=0;T=0
    while C:
        x=C&-C
        if subset>>idx&1:T|=x
        idx+=1;C^=x
    return T

def test(n,E,A,F,counts):
    Y=max(F)+1
    assert len(set(F))==Y
    h=E+[(a,n)for a in A];m=len(h);q=5
    X=[]
    for i in range(q):
        X.extend((i*n+x,i*n+y) for x,y in E)
        X.extend((i*n+x,n*q+y) for x,y in zip(A,F))
    N=q*n+Y
    C=cycle_masks(n+1,h)
    packs=union_list(C)
    full=(1<<m)-1
    def valid(mask):
        deg=[0]*N
        for i,(x,y) in enumerate(X):
            if mask>>i&1:deg[x]+=1;deg[y]+=1
        return all(z in [0,2] for z in deg)
    def split(T):
        return any(S&T==T and all(c&T!=T for c in L) for S,L in packs)
    factors={}
    for c in C:
        S=(c>>len(E))
        selected=[F[i] for i in range(len(F)) if (S>>i)&1]
        single=len(set(selected))<2
        assert valid(c)==single
        loss=restrict_loss(n+1,h,c)
        assert loss==restrict_loss(N,X,c)
        if not single:
            two=c|(c<<m)
            assert valid(two)
            assert restrict_loss(N,X,two)==2*loss
            assert valid(c|(c<<(2*m))) and valid((c<<m)|(c<<(3*m)))
            counts[1]+=1
        counts[0]+=1
        for _ in range(7):
            T=maskpath(c,rng.randrange(1,1<<c.bit_count()))
            a=restrict_loss(n+1,h,T)
            assert a==restrict_loss(N,X,T)
            counts[2]+=1
            if not split(T):
                f=1|(rng.getrandbits(max(0,20-a))<<a)
                factors[T]=f
    r=rank(n+1,h,full)
    for i in range(r):
        # check rank with restrictions and nontrivial lower order path factors
        target=full
        if i:target=rng.getrandbits(m)
        r1=rank(n+1,h,target)
        acc=0
        for s,pack in packs:
            if s&~target:continue
            part=1
            for t,f in factors.items():
                if t&s==t:
                    assert sum(t&c==t for c in pack)==1
                    part=conv(part,f,r1+1)
            acc^=part
        assert acc&((1<<r1)-1)==0
        counts[3]+=1

if __name__=='__main__':
    counts=[0]*4
    for n in range(3,8):
        for trial in range(25):
            E=[(i,(i+1)%n)for i in range(n)]
            O=[e for e in combinations(range(n),2) if e not in E and e[::-1] not in E]
            E+=rng.sample(O,min(len(O),rng.randrange(3)))
            A=rng.sample(range(n),rng.randrange(2,min(n,5)+1))
            y=rng.randint(2,min(len(A),3));F=[*range(y)]+[rng.randrange(y)for _ in range(len(A)-y)]
            test(n,E,A,F,counts)
    print("cycles, doubled cycles, restriction tests, polynomial restrictions",counts)
    checks=0
    for k in range(15):
        for _ in range(1000):
            a=rng.getrandbits(2*k+2)|1
            assert step(conv(a,a,2*k+2),2*k+1)==step(a,k)
            checks+=1
    print("diagonal coefficient checks",checks)
