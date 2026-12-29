"""Parity correction and spacing controls for aggregate_join.md."""
from itertools import permutations,combinations
from collections import Counter
from random import Random

def graph(perm):
    n=len(perm)
    return list(zip(range(n-1),range(1,n)))+list(zip(perm,perm[1:]))

def check_forest(n,edges):
    comp=list(range(n))
    for u,v in edges:
        a,b=comp[u],comp[v]
        assert a!=b
        comp=[a if i==b else i for i in comp]

def indices(mask):
    while mask:
        a=mask & -mask
        yield a.bit_length()-1
        mask-=a

def test(n,perm,g,out):
    edges=graph(perm)
    q=len(edges)
    cost=[g.randrange(100,950)+2 for _ in edges]
    total=(1<<q)-1
    # Two units per turn. With prescribed boundary the number of turns is
    # number of edges minus half the fixed odd-site count.
    prices=[0]*(1<<q)
    parity=[0]*(1<<q)
    for i,(a,b) in enumerate(edges):
        for m in range(1<<i):
            prices[m+(1<<i)]=prices[m]+cost[i]
            parity[m+(1<<i)]=parity[m]^(1<<a)^(1<<b)
    assert parity[total]==0
    even=[m for m in range(1<<q) if not parity[m]]
    for t in range(1,4):
        for ban in combinations(range(q),t):
            x=sum(1<<i for i in ban)
            j=min((f^x for f in even if f&x==x),key=prices.__getitem__)
            assert not j&x and parity[j]==parity[x] and not parity[total^j^x]
            check_forest(n,[edges[i] for i in indices(j)])
            out["deletions"]+=1
            deg=Counter(v for i in indices(j) for v in edges[i])
            z={v for i in ban for v in edges[i]}|{0,n-1}|{v for v in deg if deg[v]>=3}
            # Compute all residual distances and all forest distances in the
            # path metric with the constant turn charge at the head.
            dist=[]
            for mask in (j,total^j^x):
                d=[[0 if a==b else 10**9 for a in range(n)] for b in range(n)]
                for e in indices(mask):
                    a,b=edges[e]
                    d[a][b]=d[b][a]=min(d[a][b],cost[e])
                for k in range(n):
                    for a in range(n):
                        for b in range(a+1,n):
                            if d[a][k]+d[k][b]<d[a][b]:
                                d[a][b]=d[b][a]=d[a][k]+d[k][b]
                dist.append(d)
            for a,b in combinations(range(n),2):
                if max(d[a][b] for d in dist)<10**9:
                    assert dist[0][a][b]<=dist[1][a][b]
                    out["residual comparisons"]+=1
                if a not in z and b not in z and a in deg and b in deg:
                    assert deg[a]==deg[b]==2

def spaced(n,g,out):
    # Construct abstract links on n runs, using two ranks once per run in
    # any circuit. All gap lengths at least 100, all turn charges at most 21.
    forest=[[] for x in range(n)]
    t=g.randrange(100,1000)
    comp=list(range(n))
    for _ in range(n*2):
        a,b=g.sample(range(n),2)
        if comp[a]==comp[b]:
            # An additional link creates a cycle whose number of edges
            # equals the number of intervals it removes, also for a digon.
            distance={a:0}
            queue=[a]
            for v in queue:
                for u in forest[v]:
                    if u not in distance:
                        distance[u]=distance[v]+1
                        queue.append(u)
            k=distance[b]+1
            lost=sum(100*g.randint(2*t,3*t) for _ in range(k))
            added=sum(g.randint(100,t)+2*g.randint(1,21) for _ in range(k))
            assert added<lost
            out["spaced exchange ledgers"]+=1
        else:
            forest[a].append(b)
            forest[b].append(a)
            x,y=comp[a],comp[b]
            comp=[x if i==y else i for i in comp]

if __name__=="__main__":
    assert __debug__
    g=Random(428)
    out=Counter()
    for n in range(3,7):
        for p in permutations(range(1,n-1)):
            test(n,(0,)+p+(n-1,),g,out)
    for _ in range(500):
        spaced(g.randint(2,30),g,out)
    for key,value in out.items():
        print(key,value)
