"""Synthetic checks for expensive_approaches.md, with no graph realization."""
from collections import Counter,defaultdict
from random import Random


def test(r,k,T,F):
    labels=list(range(k))
    requests=[(i,(i+1)%k) for i in labels]
    r.shuffle(requests)
    bins=defaultdict(list)
    for x,y in requests:
        bins[r.randrange(1+k//3)].append((x,y) if r.randrange(2) else (y,x))
    graph=defaultdict(list)
    old=0
    after=0
    a,b=0,0
    def edge(x,y,w):
        nonlocal after
        graph[x].append((y,w))
        graph[y].append((x,w))
        after+=w
    for rid,gaps in bins.items():
        for j,(x,y) in enumerate(gaps):
            l=(rid,j,0)
            u=(rid,j,1)
            cost=r.randrange(1,T//4+1)
            gap=F+r.randrange(0,2*F)
            if len(gaps)==1: gap-=cost
            old+=gap+cost
            edge(x,l,T)
            edge(y,u,T)
            edge(u,(rid,(j+1)%len(gaps),0),gap)
    seen=set()
    assert after>old and all(len(adj)==2 for adj in graph.values())
    for v in graph:
        if v in seen: continue
        a+=1
        stack=[v]
        total=0
        while stack:
            u=stack.pop()
            if u in seen: continue
            seen.add(u)
            for w,cost in graph[u]:
                total+=cost
                stack.append(w)
        assert total>=2*F
    return a


if __name__=="__main__":
    r=Random(20261229)
    counts=Counter()
    for _ in range(6000):
        k=r.randrange(1,30)
        T=r.randrange(8,80)
        F=T*r.randrange(10,500)
        counts[test(r,k,T,F)]+=1
    print("Rethreadings by number of resulting circuits",dict(sorted(counts.items())))
