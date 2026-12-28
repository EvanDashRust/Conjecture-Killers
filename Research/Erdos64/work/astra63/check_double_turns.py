"""Arithmetic and transition-system controls. Python 3, no packages."""
from itertools import product, combinations, permutations
from random import Random


def lower_w(d):
    return max(12-2*d, 1, (d+3)//4-1, (7*d-46+12)//13)


def layers(a, x, y):
    """Smallest symbolic aggregate bounds respecting (5), y <= a."""
    w_i = max(2,24-2*y)
    w_j = max(2,24-2*x,2*a-x-2)
    M=max(2*y+2+w_i,2*x+2+w_j)
    W=2*M-4*min(x,y)-4
    Z=w_i+w_j
    E=(x+y)//2
    assert W>=Z
    assert W>=max(a+5,E+5)
    assert W+Z>=2*max(a+2,E)
    assert W+Z>=3*a-4
    assert 3*(W+Z)>=8*E-8
    return a,W,Z,E


n=0
catalog=[]
for a in range(2,76):
    for x in range(2,76):
        for y in range(2,a+1):
            z=layers(a,x,y)
            if max(a,x)<=12:
                catalog.append(z)
            n+=1
print("Symbolic nonbare layers:",n)


def chain(g):
    seams=len(g)-1
    a=sum(x[0] for x in g)+2*seams
    e=g[0][3]+g[-1][3]
    expected=sum(x[1] for x in g)-min(x[1]-x[2] for x in g)
    S=expected+sum(10 if row[0]==0 else 1 for row in (g[0],g[-1]))
    assert S>=max(a,e)+2
    assert S<=16*(S-max(a,e))


rng=Random(730131)
n=0
for t in range(2,10):
    for bits in product((0,1),repeat=t):
        if not any(bits) or any(p==q==0 for p,q in zip(bits,bits[1:])):
            continue
        for _ in range(90):
            chain([rng.choice(catalog) if u else (0,0,-6,1) for u in bits])
            n+=1
print("Chains and symbolic endpoint prices:",n)

# No-cut proof. For each tournament of possible chart certificates, take the
# weakest budgets consistent with (3), (4) and the individual lower estimates.
n=0
for d in product(range(2,32),repeat=3):
    for T in product((0,1),repeat=3):
        edges=[(x,y) if not v else (y,x) for (x,y),v in
               zip(((0,1),(0,2),(1,2)),T)]
        B=[max(26,2*q+4,sum(d)-q) for q in d]
        for i,j in edges:
            B[j]=max(B[j],2*d[i]+d[j])
        S=sum(B)-2*sum(d)-6
        for i,j in edges:
            cap=(B[j]-d[j])//2
            assert cap+2<=S and S<=16*(S-cap)
        n+=1
print("No-cut chart orientations:",n)

# Three actual turn patterns on paired occurrences in a connected 4-regular
# support. The original circuit is in its cyclic order. All duties need only
# the local transition set, so degree-two positions can be ignored.
def words(X):
    if not X:
        yield []
        return
    p=X[0]
    for q in X[1:]:
        for rest in words([z for z in X if z not in (p,q)]):
            yield [(p,q)]+rest


def circuit(word,state):
    k=len(word)*2
    joins={}
    for i in range(k):
        a,b=2*i+1,2*((i+1)%k)
        joins[a]=b
        joins[b]=a
    m={}
    for (u,v),choice in zip(word,state):
        a,b,c,d=2*u,2*u+1,2*v,2*v+1
        for x,y in [((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))][choice]:
            m[x]=y
            m[y]=x
    x=0
    for t in range(1,k+1):
        x=joins[m[x]]
        if not x:
            return t==k
    raise AssertionError


def connected(states):
    if not states:
        return False
    rem=set(states)
    stack=[rem.pop()]
    while stack:
        r=stack.pop()
        for q in tuple(rem):
            if sum(x!=y for x,y in zip(q,r))<=2:
                rem.remove(q)
                stack.append(q)
    return not rem


n=0
for t in range(1,5):
    for W in words(list(range(2*t))):
        valid=[a for a in product(range(3),repeat=t) if circuit(W,a)]
        for forbidden in product(range(4),repeat=t):
            allowed=[a for a in valid if all(x!=y for x,y in zip(a,forbidden))]
            assert connected(allowed)
            # A nonflexible assignment is possible only when all three
            # transitions are feasible at every site.
            if all(i==3 for i in forbidden):
                for ex in allowed:
                    assert connected([a for a in allowed if a!=ex])
            n+=1
print("Allowed-transition connectivity tests:",n)


def sum_menu(sets):
    out={0}
    for A in sets:
        out={x+y for x in out for y in A}
    return out


# Direct synthetic interpolation, including switches where some matchings
# have fixed parity. Singles bring the number of active visits beyond 2B.
n=0
for B in range(2,8):
    for _ in range(40):
        E=list(range(10))
        rng.shuffle(E)
        W=[(E[k],E[k+1]) for k in range(0,10,2)]
        choices=[]
        for i in range(5):
            a=rng.randrange(3)
            slots=[]
            for b in range(3):
                lo=rng.randrange(B)
                A={lo,lo+1}
                if a==b:
                    if rng.randrange(2):
                        lo=rng.randrange(B-1)
                        A={lo,lo+2}
                    else:
                        A=set()
                if A and rng.randrange(2):
                    A.add(rng.randrange(B+1))
                slots.append(A)
            choices.append(slots)
        out=set()
        for state in product(range(3),repeat=5):
            F=[A[i] for A,i in zip(choices,state)]
            if all(F) and circuit(W,state):
                out |= sum_menu(F)
        assert out
        for k in range(8*B):
            i=rng.randrange(B)
            out={x+y for x in out for y in {0,i,i+1,B}}
        assert all(c in out for c in range(min(out)+2*B*B,max(out)-2*B*B+1))
        n+=1
print("Full price interpolation fixtures:",n)
