"""Check finite inequalities and the modified dirty-side accounting.
Standard Python 3. No expansion, compactness or graph theorem is tested.
"""
from collections import Counter
from fractions import Fraction as F
from random import Random

C = Counter()
rng = Random(72364)
for c in (1,2,3,4,10,25,80,128,1024,120000):
    A=1
    while c*9**A*4>10**A or 2**A<4*c:
        A+=1
    for r in range(1,12):
        for k in (r,r+1,3*r,20*r,100*r,10000*r):
            # Log R = r and log m = k. Cancel the common power r^A.
            f = (r+k)**A
            f_child_scaled = (5*r+4*k)**A
            assert 10**A*f_child_scaled <= 9**A*5**A*f
            assert c*(5**A*r**A+f_child_scaled)*2<=f*5**A
            C['log potential expansion'] += 1
            # Along a single token path, choose arbitrary intervening sparse
            # decreases. The sum of f charges is paid by the root at factor 2.
            x = 100*k
            paid = 0
            while x>=100*r:
                paid += (100*r+x)**A
                x = 4*x//5-rng.randrange(12)
            assert paid <= 2*(100*r+100*k)**A
            C['shared cutoff charges'] += 1
for N in range(10,85):
    for ceil_4t in range(2,3*N):
        B=min(ceil_4t+3,N-1)
        for size in {1,ceil_4t,N-5,N-4}:
            if size<=ceil_4t and size<N-4:
                assert size+3<=B<N
                C['one clean side order'] += 1
        for d in range(25):
            assert F(d*(N-4),N)*2>=d
            C['large-side count including small N'] += 1


def batch(items,cut):
    b=set()
    for A in items:
        b |= A
        if len(b)>=cut:
            yield b
            b=set()
    if b:
        yield b


for _ in range(600):
    N=rng.randint(12,31)
    # B contains all common sites. Robust sites and disjoint sides have the
    # indicated endpoint supports. The construction only checks coverage.
    q=4
    B=set(range(q))
    V=list(range(q,q+20))
    adj=[set() for _ in range(q+20)]
    def edge(u,v):
        if u!=v:
            adj[u].add(v)
            adj[v].add(u)
    sides=[]
    for i in range(55):
        w=rng.randint(1,35)
        A=list(range(len(adj),len(adj)+w))
        adj.extend(set() for v in A)
        for j in range(1,w):
            edge(A[j-1],A[j])
        poles=set(rng.sample(V,rng.randint(1,2)))
        for v in poles:
            edge(v,rng.choice(A))
        sides.append((set(A),poles))
    allsites=set(range(len(adj)))
    for v in allsites:
        for b in B:
            if rng.randrange(3):
                edge(v,b)
    marks={v for v in allsites if rng.randrange(43)==0}
    dirty=[(A,p) for A,p in sides if A&marks or len(A)>=N-4]
    nd=len(dirty)
    assert nd<=len(marks)+2*F(len(adj),N)
    residual=allsites - B - set().union(*(A for A,p in dirty))
    dirty_poles=set().union(*(p for A,p in dirty))
    pieces=[(residual|B,(marks & residual)|B|dirty_poles)]
    for body in batch([A for A,p in dirty],55):
        poles=set().union(*(p for A,p in dirty if A<=body))
        pieces.append((body|B|poles,(marks & body)|B|poles))
    copies=Counter(v for A,E in pieces for v in A)
    assert set(copies)==allsites
    for A,E in pieces:
        assert E<=A and A&marks<=E
        assert all(copies[v]==1 and adj[v]<=A for v in A-E)
    assert sum(len(E) for A,E in pieces) <= len(marks)+len(B)*len(pieces)+4*nd
    assert sum(len(A) for A,E in pieces) <= len(adj)+len(B)*len(pieces)+2*nd
    C['synthetic clipped star covers'] += 1

print('Logarithmic mark charge and finite cutoff checks')
for k,v in sorted(C.items()):
    print(f'{k}  {v}')
print('All assertions passed')
