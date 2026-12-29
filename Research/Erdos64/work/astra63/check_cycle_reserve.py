"""Replay tour and rank steps independently from the existence of a reserve."""
from itertools import product
from random import Random

rng = Random(64_729)
repairs = paths = 0


def rank(R):
    pivots = {}
    for x in R:
        while x:
            i=x.bit_length()
            if i not in pivots:
                pivots[i]=x
                break
            x ^= pivots[i]
    return len(pivots)


def words(names):
    if not names:
        yield []
    else:
        a=min(names)
        for q in words(names-{a}):
            for i in range(len(q)+1):
                yield [a]+q[:i]+[a]+q[i:]


def card(x):
    return x.bit_count()


def pick(n, x):
    return [i for i in range(n) if (x>>i)&1]


def matrix(labels, diag):
    M=[]
    for i in range(len(labels)//2):
        a,b=(j for j,k in enumerate(labels) if k==i)
        v=diag & (1<<i)
        for k in labels[a+1:b]:
            v ^= 1<<k
        M.append(v)
    return M


def components(L,diag,X):
    m=len(L)
    pairs=[(2*i+1,(2*i+2)%(2*m)) for i in range(m)]
    for j in range(m//2):
        a,b=(i for i,k in enumerate(L) if k==j)
        if X>>j&1:
            f=0 if diag>>j&1 else 1
            pairs.extend([(2*a,2*b+f),(2*a+1,2*b+1-f)])
        else:
            pairs.extend([(2*a,2*a+1),(2*b,2*b+1)])
    P=list(range(2*m))
    for i,j in pairs:
        if P[i]!=P[j]:
            a,b=P[i],P[j]
            P=[a if k==b else k for k in P]
    return len(set(P))

def exercise(L,d):
    global repairs, paths
    n=len(L)//2
    M=matrix(L, d)
    count=[components(L,d,x) for x in range(1<<n)]
    ok={x for x in range(1<<n) if count[x]==1}
    for x in range(1<<n):
        r=rank([M[i]&x for i in pick(n,x)])
        assert count[x]==1+card(x)-r
        assert max(card(y) for y in ok if y&~x==0)==r
        repairs+=1
    for x in ok:
        for y in ok:
            if x!=y:
                assert any(z!=x and ((z^x)&~(x^y))==0 and card(z^x)<=2 for z in ok)
                paths+=1
    for left in range(1<<n):
        right=(1<<n)-1-left
        r=rank([M[i]&right for i in pick(n,left)])
        a=rank([M[i]&left for i in pick(n,left)])
        I=0
        for i in pick(n,left):
            J=I|1<<i
            if rank([M[j]&right for j in pick(n,J)])>card(I):
                I=J
        K=0
        for i in pick(n,right):
            J=K|1<<i
            if rank([M[j]&I for j in pick(n,J)])>card(K):
                K=J
        assert card(I)==card(K)==r
        assert max(card(y) for y in ok if y&~(I|K)==0)>=2*r-a


for n in range(1,5):
    cases=0
    for L in words(set(range(n))):
        for d in range(1<<n):
            exercise(L,d)
            cases+=1
    print("switches",n,"templates",cases)
print("repairs",repairs,"coordinate routes",paths)

def joins(L):
    return {(2*x+1,2*y) for x,y in zip(L,L[1:]+L[:1])}


for _ in range(7500):
    n=rng.randint(2,20)
    d=rng.randrange(1<<n)
    a=list(range(2*n))
    rng.shuffle(a)
    b=a[:]
    for j in range(rng.randint(1,3)):
        x,y=rng.sample(range(len(b)),2)
        b[x],b[y]=b[y],b[x]
    r=rng.randrange(1<<n)
    U=components([x//2 for x in a],d,r)
    V=components([x//2 for x in b],d,r)
    assert abs(U-V)<=len(joins(a)^joins(b))
print("reordered contacts",7500)

# Any arithmetical crossing by moves changing at most two prices must hit a reserve.
checks=0
for H in range(1,9):
    for width in range(2*H,3*H+1):
        for x,a,b in product(range(-2*H,0),range(-H,H+1),range(-H,H+1)):
            if x+a+b>=0:
                assert x+a+b<=width
                checks+=1
print("reserve crossings",checks)
