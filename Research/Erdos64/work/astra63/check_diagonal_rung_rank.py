"""Finite Boolean determinant checks for arbitrary diagonal rung selections."""
from itertools import combinations, permutations
from random import Random


def rank(rows):
    pivots={}
    for row in rows:
        while row:
            p=row & -row
            if p not in pivots:
                pivots[p]=row
                break
            row^=pivots[p]
    return len(pivots)


def diag(A,t):
    return [r^(t & 1<<i) for i,r in enumerate(A)]


def det(A,s):
    return int(rank([(r&s) ^ (((1+(r&s).bit_count())&1)<<i)
                     for i,r in enumerate(A) if s>>i&1])==s.bit_count())


def traversal(P,Q,s):
    p=[x for x in P if s>>x&1]
    q=[x for x in Q if s>>x&1]
    if not p:return 1
    nei={}
    for row in (p[1:]+p[:1],q):
        for x,y in zip(row[::2],row[1::2]):
            nei.setdefault(x,[]).append(y)
            nei.setdefault(y,[]).append(x)
    used=set();todo=p[:1]
    while todo:
        x=todo.pop()
        if x not in used:
            used.add(x)
            todo.extend(nei[x])
    return int(len(used)==len(p))


def test(A,t,conditions,rails=None):
    n=len(A)
    B=diag(A,t)
    r=rank(B)
    cols=B+conditions
    d=n-rank(cols)
    kernel=[]
    pivots={}
    for x in range(1,1<<n):
        if all((x&r).bit_count()%2==0 for r in cols):
            if rank(kernel+[x])>len(kernel):kernel.append(x)
    assert len(kernel)==d
    supports=[0]
    for x in kernel:supports.extend([s^x for s in supports])
    f=[det(A,s) for s in supports]
    largest=max((s.bit_count() for s,z in zip(supports,f) if z),default=0)
    assert largest>=d-r//2
    if rails:
        P,Q=rails
        for s,z in zip(supports,f):
            assert not s.bit_count()%2
            assert z==traversal(P,Q,s)*traversal(Q,P,s)
    for i in range(d):
        for mask in range(1<<d):
            if mask>>i&1:f[mask]^=f[mask^(1<<i)]
    order=max(mask.bit_count() for mask,a in enumerate(f) if a)
    assert order<=r//2
    return d-r//2>0,order==r//2 and order>0


def main():
    rng=Random(10201)
    cases=pos=tight=0
    for n in range(1,6):
        for mask in range(1<<(n*(n-1)//2)):
            A=[0]*n
            for j,(a,b) in enumerate(combinations(range(n),2)):
                if mask>>j&1:
                    A[a]|=1<<b;A[b]|=1<<a
            for t in range(1<<n):
                x,y=test(A,t,[])
                cases+=1;pos+=x;tight+=y
    print("All graph and diagonal combinations through five sites",cases,
          "positive bounds",pos,"nonconstant degree ties",tight)
    cases=pos=0
    for n in range(2,11):
        P=list(range(n))
        for _ in range(250):
            Q=P.copy();rng.shuffle(Q)
            A=[sum(1<<j for j in P if (j-i)*(Q.index(j)-Q.index(i))<0) for i in P]
            t=rng.getrandbits(n)
            L=[(1<<n)-1]+[rng.getrandbits(n) for i in range(rng.randrange(3))]
            x,y=test(A,t,L,(P,Q))
            pos+=x;cases+=1
    print("Ordered tests with even size and optional homogeneous rows",cases,
          "positive bounds",pos)
    print("No unrestricted permutation lower bound tested")


if __name__=="__main__":main()
