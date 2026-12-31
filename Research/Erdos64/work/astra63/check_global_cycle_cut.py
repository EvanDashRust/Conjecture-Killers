"""Sign changes for surgery and splitting paired trails. Standard Python 3."""
from collections import Counter
from itertools import permutations, product
from random import Random

rng = Random(22032008)
C = Counter()


def check_surgery(n, order, signs):
    # Vertex j is a large bin. Its two connector tips are (j,0),(j,1).
    # A retained V segment joins each (j,1) to (order[j],0).
    # Small arc i plus its connectors joins consecutive large bins i,i+1.
    nextS = {}
    mismatch = []
    for i in range(n):
        j = (i+1)%n
        a = (i,signs[i])
        b = (j,1-signs[j])
        nextS[a],nextS[b] = b,a
        mismatch.append(a[1]==b[1])
    nextV = {}
    for i in range(n):
        a,b = (i,1),(order[i],0)
        nextV[a],nextV[b] = b,a
    seen = set()
    f=0
    for x in nextS:
        if x in seen: continue
        f+=1
        u = x
        while u not in seen:
            seen.add(u)
            v = nextS[u]
            assert v not in seen
            seen.add(v)
            u = nextV[v]
        assert u==x
    assert len(seen)==2*n
    assert sum(mismatch)<=2*(n-f)
    C['splice sign inequality']+=1
    C['splice with at least one mismatch']+=bool(sum(mismatch))


for n in range(1,7):
    for p in permutations(range(n)):
        for s in product(range(2),repeat=n):
            check_surgery(n,p,s)


def paired_graph():
    # Random union of distinct longish simple cycles. We test the change
    # under splitting, no lower bound on girth is needed for this check.
    n = rng.randrange(8,35)
    edges = []
    adj = [[] for _ in range(n)]
    for _ in range(rng.randrange(3,13)):
        cycle = rng.sample(range(n),rng.randrange(3,n))
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            adj[a].append(len(edges))
            adj[b].append(len(edges))
            edges.append((a,b))
    O,P = {},{}
    for i,e in enumerate(adj):
        rng.shuffle(e)
        for j,a in enumerate(e): O[i,a] = j
        rng.shuffle(e)
        for a,b in zip(e[::2],e[1::2]):
            P[i,a],P[i,b] = b,a
    def count():
        return sum((O[x,k]<O[x,P[x,k]]) == (O[y,k]<O[y,P[y,k]])
                   for k,(x,y) in enumerate(edges))
    def trails():
        done=set()
        L=[]
        for k,(a,b) in enumerate(edges):
            if k in done: continue
            T=[]
            x,y=a,b
            while k not in done:
                T.append((x,k))
                done.add(k)
                j=P[y,k]
                x,y=y,sum(edges[j])-y
                k=j
            L.append(T)
        assert len(done)==len(edges)
        return L
    while True:
        W = trails()
        bad = next((t for t in W if len(set(x for x,k in t))<len(t)),None)
        if bad is None: break
        i,j = next((i,j) for j,(x,k) in enumerate(bad) for i in range(j)
                   if bad[i][0]==x)
        x=bad[i][0]
        e,f=bad[i][1],bad[j][1]
        a,b=P[x,e],P[x,f]
        old=count()
        P[x,e],P[x,b]=b,e
        P[x,f],P[x,a]=a,f
        assert abs(count()-old)<=4
        assert len(trails())==len(W)+1
        C['split preserving all but four comparisons']+=1


for k in range(500):
    paired_graph()

for d in range(2,4000,2):
    m=d-1
    mid=sum(4*s>=m and 4*(m-s)>=m for s in range(d))
    assert 2*mid>=d-4
    C['central incidence counts']+=1
for j in range(2,3000):
    p = 1-(1-1/j)**j-(1-1/j)**(j-1)
    assert p>=.23
    C['sampled two or more neighbors']+=1

print('Ordered-bin surgery controls')
for k,v in sorted(C.items()):
    print(f'{k}  {v}')
print('All assertions passed')
