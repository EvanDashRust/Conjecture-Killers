"""Independent finite checks for the three-lane local operations."""
from itertools import combinations, permutations, product
from math import gcd
from random import Random
from collections import defaultdict

assert __debug__
letters = ("AB","AC","BC")
rng = Random(672)

def words(f,L):
    guards = tuple(x for x in letters if x!=L)
    for K,M in permutations(guards):
        for pair in (None,(5,6),(6,7),(5,7)):
            out=[(f,1,2)]
            if K!=f: out.append((K,3,4))
            if pair: out.append((L,*pair))
            if M!=f: out.append((M,8,9))
            out.append((f,10,11))
            yield out

# Form the actual unit rail subgraphs and two used tripod paths per cap,
# with one center per selected rung. Interiors of different rungs private.
def local(word):
    edges={tuple(sorted(((u,i),(u,i+1)))) for u in "ABC" for i in range(12)}
    for L,i,j in word:
        for x in L:
            for h in range(i,j):
                edges.remove(((x,h),(x,h+1)))
            for h in (i,j):
                edges.add(((x,h),("x",h)))
    return edges
def components(edges):
    G=defaultdict(list)
    for a,b in edges:
        G[a].append(b);G[b].append(a)
    rem=set(G);out=[]
    while rem:
        a=rem.pop()
        W={a};Q=[a]
        while Q:
            x=Q.pop()
            for t in G[x]:
                if t in rem:
                    rem.remove(t);Q.append(t);W.add(t)
        assert all(len(G[x]) in (1,2) for x in W)
        out.append(frozenset(x for x in W if len(G[x])==1))
    return out

pairings=connections=0
for f,L in product(letters,repeat=2):
    other=next(x for x in "ABC" if x not in f)
    expected={frozenset((x,i) for x in f) for i in (0,12)}
    expected.add(frozenset(((other,0),(other,12))))
    for W in words(f,L):
        E=local(W)
        parts=components(E)
        assert len(parts)==3 and set(parts)==expected
        pairings+=1
        for p in permutations("ABC"):
            for bits in product((0,1),repeat=3):
                start=dict(zip("ABC",(12*x for x in bits)))
                if start[f[0]]!=start[f[1]]:continue
                outer=[((a,12-start[a]),(b,start[b])) for a,b in zip(p,p[1:]+p[:1])]
                assert components([*E,*outer])==[frozenset()]
                connections+=1
print("portal pairings",pairings,"complete oriented tours",connections)

prices=0
for _ in range(5000):
    limbs={i:{u:rng.randint(1,20) for u in "ABC"} for i in range(1,12)}
    limbs[6][rng.choice("ABC")]=rng.choice((1,2))
    x={u:[0] for u in "ABC"}
    for i in range(1,12):
        for u in x: x[u].append(x[u][-1]+rng.randint(45,90))
    def S(L,i,j):
        return sum(x[u][j]-x[u][i]-limbs[j][u]-limbs[i][u] for u in L)
    for f in letters:
        A=[sum(S(*t) for t in W) for L in letters for W in words(f,L)]
        g=gcd(*(a-A[0] for a in A))
        assert min(A)>0 and g>0 and 8%g==0
        prices+=1
print("different payable menus",prices)

helpers=0
for a,b,c in product(range(1,17),repeat=3):
    if min(a,b,c)>2: continue
    p,t,v=a+c,a+b,b+c
    for orientation, rev in product((-1,1),repeat=2):
        xa=[orientation*2*t*i for i in sorted(rng.sample(range(1,60),5))]
        xb=[rev*2*t*i for i in sorted(rng.sample(range(1,60),5))]
        for j,k in ((0,1),(4,3)):
            # Approach from a point 1 beyond the outer helper.
            D=abs(xa[j]-xa[2])+1
            opts=[D+p]
            for l in (j,k):
                paid=1+abs(xa[l]-xa[j])+t+abs(xb[2]-xb[l])+v
                opts.append(paid)
            opts.append(1+t+abs(xb[j]-xb[k])+t+abs(xa[2]-xa[k])+p)
            eff=[v-D for v in opts]
            assert min(opts)>0
            assert eff[-1]-p-eff[1]+eff[2]==2*t
            h=gcd(*eff)
            assert h & (h-1)==0
            helpers+=1
print("direction-dependent effective menus", helpers)
print("OK; no test of the projection and existence inputs")
