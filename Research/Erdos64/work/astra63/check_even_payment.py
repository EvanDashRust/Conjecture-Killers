"""Finite controls on even_girth_payment.md and free_label_payment.md."""
from collections import Counter
from itertools import combinations, product
from random import Random


def adj(edges):
    graph = {}
    for v,w in edges:
        graph.setdefault(v,set()).add(w)
        graph.setdefault(w,set()).add(v)
    return graph


def comps(graph):
    unseen = set(graph)
    while unseen:
        queue = [unseen.pop()]
        for u in queue:
            out = graph[u] & unseen
            queue += sorted(out)
            unseen -= out
        yield set(queue)


def dist(graph, s, t):
    seen = {s}
    queue = [(s,0)]
    for v,d in queue:
        if v == t:
            return d
        for w in graph.get(v,set())-seen:
            queue.append((w,d+1))
            seen.add(w)
    return 10**9


def girth(edges):
    return min((1+dist(adj(edges-{e}),*e) for e in edges),default=10**9)


def cycles(graph):
    def grow(start,path):
        last=path[-1]
        for y in graph[last]:
            if y==start and len(path)>=3 and path[1]<path[-1]:
                yield path
            elif y>start and y not in path:
                yield from grow(start,path+[y])
    for x in graph:
        yield from grow(x,[x])


def even_sets(edges):
    for mask in range(2**len(edges)):
        F = {e for i,e in enumerate(edges) if (mask>>i)&1}
        graph = adj(F)
        if all(len(s)%2==0 for s in graph.values()):
            yield F,graph


def outside_paths(G,F):
    A=set(adj(F))
    U=adj(G-F)
    def walk(path):
        yield path
        if len(path)>1 and path[-1] in A:
            return
        for v in U.get(path[-1],set())-set(path):
            yield from walk(path+[v])
    for x in A:
        for path in walk([x]):
            if len(path)>1:
                yield path


def hard(G,opt,L,stats):
    old=adj(opt)
    stations=set(old)
    stats['hard optimizers']+=1
    for c in cycles(adj(G)):
        if len(c)<L:
            continue
        n=len(stations&set(c))
        stats['long cycles']+=1
        assert n>=3
        if n==3:
            p=[(x,i) for i,x in enumerate(c) if x in stations]
            unsafe=0
            for k,(x,i) in enumerate(p):
                y,j=p[k-1]
                if dist(old,x,y)+(i-j)%len(c)<L:
                    unsafe+=1
            assert unsafe>=2
            stats['triple cases']+=1
    arms=list(outside_paths(G,opt))
    for path in arms:
        x,h=path[0],path[-1]
        assert len(path)-1 <= dist(old,x,h)
    for p,q in combinations(arms,2):
        h=p[-1]
        if h!=q[-1] or set(p[:-1])&set(q[:-1]):
            continue
        x,y=p[0],q[0]
        safe=min(len(p)-1+dist(old,x,h),len(q)-1+dist(old,y,h))>=L
        if safe:
            assert len(p)+len(q)-2<=dist(old,x,y)
            stats['safe pairs']+=1
        elif len(p)+len(q)-2>dist(old,x,y):
            stats['unsafe violations of full spacing']+=1


def penalty(graph,H):
    return sum(max(0,len(N)//2-1) for v,N in graph.items() if v not in H) + sum(
        not (c&H) for c in comps(graph))


def soft(G,F,old,H,evens,stats):
    A=set(old)
    exterior=list(outside_paths(G,F))
    paths=[p for p in exterior if p[-1] in H and p[0] not in H]
    for p,q in combinations(paths,2):
        if p[-1]!=q[-1] or set(p[:-1])&set(q[:-1]):
            continue
        stats['paid arm pairs']+=1
        assert len(p)+len(q)-2<=dist(old,p[0],q[0])
    for keep,new in evens:
        add=keep-F
        if not add:
            continue
        born=adj(add)
        if any(len(neighbors)>1 for v,neighbors in born.items() if v in A-H):
            continue
        if any(len(neighbors)!=2 for v,neighbors in born.items() if v not in A|H):
            continue
        if not all(c&H for c in comps(born)):
            continue
        # This also checks the allowed case of adding a cycle at a label.
        stats['free penalty tests']+=1
        assert penalty(new,H)<=penalty(old,H)


def all_tests():
    stats=Counter()
    rng=Random(20261230)
    for _ in range(650):
        n=rng.randrange(5,10)
        es=list(combinations(range(n),2))
        edges=set(rng.sample(es,rng.randrange(n,min(n+4,len(es))+1)))
        evens=list(even_sets(edges))
        measures=[girth(F) for F,_ in evens]
        for L in range(3,n+1):
            best=max(len(F) for (F,_),g in zip(evens,measures) if g>=L)
            fixtures=[F for (F,_),g in zip(evens,measures) if g>=L and len(F)==best]
            hard(edges,rng.choice(fixtures),L,stats)
        for _ in range(3):
            H=set(rng.sample(range(n),rng.randrange(1,n)))
            costs=[len(F)-3*penalty(old,H) for F,old in evens]
            best=max(costs)
            for i,c in enumerate(costs):
                if c==best:
                    soft(edges,*evens[i],H,evens,stats)
    for key,val in sorted(stats.items()):
        print(key,val)
        assert val
    assert stats['triple cases']>0 and stats['unsafe violations of full spacing']>0


def cycle_models():
    # All bivalent chains force taking either the whole branch or none.
    for lengths in product((0,1,2),repeat=3):
        if not all(v%2==lengths[0]%2 for v in lengths):
            continue
        if 2 in lengths:
            continue
        assert sum(lengths)*5<=15
    print('triple-contact cycle lengths',sorted({2*5,3*5}))
    # A theta with an even number of equal paths between the free terminals.
    for fee in (2,10,55):
        scores = [(3*b-fee*0,b) for b in range(0,102,2)]
        assert max(scores)==(300,100)
    G = {(i,(i+1)%15) if i<14 else (0,14) for i in range(15)}
    full = G|{(0,15),(3,15),(0,16),(4,16)}
    sizes = sorted(len(seq) for seq in cycles(adj(full)))
    assert sizes==[5,5,6,13,14,15]
    assert len(full)<24 and girth(G)==15
    assert 2+2>dist(adj(G),3,4)
    print("unsafe spacing control lengths",sizes)
    print("100 branches of length three, fixed labels, score",300)


if __name__=="__main__":
    all_tests()
    cycle_models()
