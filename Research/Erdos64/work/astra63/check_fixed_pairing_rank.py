"""Binary flag and physical outside pairing checks. Standard library."""
from collections import Counter
from itertools import product, combinations
from random import Random
C=Counter()
R=Random(662900)


def inv(M):
    n=len(M)
    A=[r | (1 << (n+i)) for i,r in enumerate(M)]
    for i in range(n):
        j=next((j for j in range(i,n) if A[j]>>i & 1),None)
        if j is None:
            return None
        A[i],A[j]=A[j],A[i]
        for j in range(n):
            if j!=i and A[j]>>i & 1:
                A[j]^=A[i]
    return [r >> n for r in A]


def sub(M,I,J):
    return [sum(((M[i]>>j)&1)<<k for k,j in enumerate(J)) for i in I]


def flag(M,N):
    n=len(M)
    q=sum(u.bit_count() for u in N)%2
    while n>1:
        rows=[i for i,x in enumerate(N) if not x.bit_count()%2]
        cols=[j for j in range(n) if not sum(x>>j&1 for x in N)%2]
        if rows or cols:
            j,i=next((j,i) for j,row in enumerate(N) for i in range(n)
                     if row>>i&1 and (j in rows or i in cols))
            I,J={i},{j}
            C["single"]+=1
        else:
            a,b=next((a,b) for a,b in combinations(range(n),2)
                     if N[a].bit_count()==N[b].bit_count())
            A,B=N[a]&~N[b],N[b]&~N[a]
            assert A and B
            I,J={(A&-A).bit_length()-1,(B&-B).bit_length()-1},{a,b}
            C["pair"]+=1
        M=sub(M,[i for i in range(n) if i not in I],[j for j in range(n) if j not in J])
        N=inv(M)
        assert N is not None and sum(u.bit_count() for u in N)%2==q
        n=len(M)
    assert n==q

def mix(M):
    # Two homogeneous colour classes, zero diagonal, then one extra row.
    n=len(M)
    N=inv(M)
    assert N is not None
    q=sum(row.bit_count() for row in N)%2
    cols=sub(M,range(n),range(n))
    T=[sum(((x>>i)&1)<<j for j,x in enumerate(cols)) for i in range(n)]
    for a,b in ((0,0),(1,0),(1,1)):
        X=(1<<n)-1
        Y=X<<n
        A=[(a*X)|(x<<n) for x in M]+[(b*Y)|y for y in T]
        B=inv(A)
        if not (a or b):
            assert B is not None
            assert sum((y&Y).bit_count() for y in B[:n])%2==q
        if a==b==1:
            assert (B is None)==bool(q)
    for b in (0,1):
        # Add any row outside the affine span, here the zero row.
        X=(1<<(n+1))-1
        Y=((1<<n)-1)<<(n+1)
        A=[X|(x<<(n+1)) for x in [*M,0]]+[(b*Y)|y for y in T]
        B=inv(A)
        assert B is not None
        for block,start in ((B[:n+1],True),(B[n+1:],False)):
            assert sum((z & X).bit_count() for z in block)%2 == start
            assert sum((z & Y).bit_count() for z in block)%2 == 0
    C["mixed"]+=1


def switches(w,d):
    A=[(1<<i)&d for i in range(len(w)//2)]
    start=[]
    for i in range(len(A)):
        start.append((w.index(i),len(w)-1-w[::-1].index(i)))
    for i,j in combinations(range(len(A)),2):
        a,b=start[i]
        x,y=start[j]
        if (a<x<b) != (a<y<b):
            A[i]|=1<<j
            A[j]|=1<<i
    return A

def pairing(w,d,S,edges):
    n=len(w)
    par=list(range(2*n))
    def f(x):
        while par[x]!=x:
            x=par[x]
        return x
    def link(x,y):
        par[f(x)]=f(y)
    for i in range(n):
        if i not in edges:
            link(2*i+1,(2*i+2)%(2*n))
    for i in set(w):
        a,b=2*w.index(i),2*(n-1-w[::-1].index(i))
        if i in S:
            j=(d>>i&1)^1
            link(a,b+j)
            link(a+1,b+1-j)
        else:
            link(a,a+1)
            link(b,b+1)
    ports=[p for i in edges for p in (2*i+1,(2*i+2)%(2*n))]
    return tuple(tuple(i for i,x in enumerate(ports) if f(x)==f(y)) for y in ports)


def trial(n,h):
    w=list(range(n))*2
    R.shuffle(w)
    d=R.randrange(1<<n)
    E=sorted(R.sample(range(2*n),h))
    W=[]
    for i,x in enumerate(w):
        W.append(x)
        if i==E[0]:
            W.extend(range(n,n+2*h-2))
        elif i in E:
            j=E.index(i)-1
            W.extend([n+j,n+j+h-1])
    A=switches(W,d)
    B=[x & ((1<<n)-1) for x in A[n:]]
    D={}
    for m in range(1<<n):
        I=[i for i in range(n) if m>>i&1]
        U=inv(sub(A,I,I))
        if U is None:
            continue
        # rows of B are dummy probe to switch incidences
        T=sub(B,range(len(B)),I)
        E1=[sum(((u&r).bit_count()&1)<<i for i,u in enumerate(U)) for r in T]
        color=tuple(tuple((u&r).bit_count()%2 for u in E1) for r in T)
        P=pairing(w,d,I,E)
        assert all(len(p)==2 for p in P)
        assert P==D.setdefault(color,P)
        C["probe_states"]+=1
    C["responses"]+=len(D)
    C["rings"]+=1


for n in range(1,5):
    for M in product(range(1<<n),repeat=n):
        N=inv(M)
        if N is not None:
            flag(M,N)
            C["invertible"]+=1
            if R.randrange(8)==0:
                mix(M)
for _ in range(250):
    n=R.randrange(5,32)
    while True:
        M=[R.randrange(1<<n) for i in range(n)]
        N=inv(M)
        if N is not None:
            flag(M,N)
            mix(M)
            break
for h in range(1,7):
    for _ in range(100):
        trial(R.randrange(4,9),h)
for name,value in sorted(C.items()):
    print(name,value)
