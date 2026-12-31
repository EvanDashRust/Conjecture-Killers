"""Small graph checks for simultaneous tests; polynomial bits are little endian."""
from itertools import combinations,product
from random import Random
rng=Random(624)

def coeff(j):
    a=b=1
    for _ in range(3,j+1):a,b=b,b^(a<<1)
    return b
def identities():
    n=0
    for q in range(3,33):
        for cycle in [False,True]:
            counts=[0]*(q+1);counts[0]=1
            C={(False,False,0):1}
            for j in range(q):
                N={}
                for (start,used,amount),v in C.items():
                    for take in range(1+(not used)):
                        if j==q-1 and cycle and start and take:continue
                        key=(bool(take) if not j else start,bool(take),amount+take)
                        N[key]=N.get(key,0)^v
                C=N
            z=0
            for (_,_,i),v in C.items():z^=v<<i
            assert z==coeff(q if cycle else q+2)
            n+=1
    return n
def bits(x):
    while x:
        y=x&-x
        yield y.bit_length()-1
        x-=y
def sample(n,E):
    M=len(E); full=(1<<M)-1
    V=[(1<<i)|(1<<j) for i,j in E]
    # Eliminate the vertex incidences, retaining an actual cycle basis.
    heads={};basis=[]
    for i,a in enumerate(V):
        x=1<<i
        while a and a.bit_length() in heads:
            b,y=heads[a.bit_length()]
            a^=b;x^=y
        if not a:basis.append(x)
        else:heads[a.bit_length()]=(a,x)
    even=[0]
    for b in basis:even+=[b^a for a in even]
    assert len(set(even))==len(even)
    if len(even)==1:return (0,0,0)
    cycles=[s for s in even if s and not any(a and a!=s and a&s==a for a in even)]
    degree=[sum(i in e for e in E) for i in range(n)]
    match=[(0,0)]
    for j,a in enumerate(V):
        match+= [(m|1<<j,v|a) for m,v in match if not v&a]
    tests=[]
    for _ in range(rng.randrange(1,4)):
        F=used=0
        for j in rng.sample(range(M),M):
            if rng.randrange(3)==0:continue
            if any(degree[i]>3 and (used>>i&1) for i in E[j]):continue
            F|=1<<j;used|=V[j]
        tests.append([m for m,v in match if m&F==m])
    unions={0}
    for T in tests:unions={a|b for a in unions for b in T}
    count=min(sum(not s&t for s in even) for t in unions)
    h=count.bit_length()-1
    assert count==1<<h
    passed={s for s in even if all(sum(m&s==m for m in T)%2 for T in tests)}
    for s in even:
        a=s;ok=True
        while a:
            b=next(x for x in cycles if x&a==x)
            a^=b;ok=ok and b in passed
        assert (s in passed)==ok
    assert len(passed)>=count
    num=0
    for j in range(h):
        R=[rng.randrange(full+1) for _ in range(j)]
        groups={}
        for s in passed:
            x=tuple((s&r).bit_count()%2 for r in R)
            groups[x]=1+groups.get(x,0)
        assert all(v%2==0 and v>=1<<(h-j) for v in groups.values())
        num+=1
    return (len(even),h>0,num)

print("full-cycle and path polynomials",identities())
a=b=c=0
for n in range(3,10):
    edges=list(combinations(range(n),2))
    for _ in range(160):
        E=rng.sample(edges,rng.randint(n,min(n+4,len(edges))))
        x,y,z=sample(n,E)
        a+=x;b+=y;c+=z
print("even supports, positive rank trials, linear partitions",a,b,c)
print("PASS binary unit weights and formal one-variable runs only")
