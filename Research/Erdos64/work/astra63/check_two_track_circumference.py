"""Direct graph checks for two_track_circumference.md. No graph packages required."""

from itertools import combinations
from random import Random


def reach(adj, s, banned):
    U = {s}
    while True:
        old = len(U)
        U.update(set().union(*(adj[x] for x in U))-banned)
        if old == len(U):
            return U


def three(adj):
    V = set(range(len(adj)))
    if min(map(len,adj)) < 3:
        return False
    for a,b in combinations(V,2):
        T = V-{a,b}
        if reach(adj,min(T),{a,b}) != T:
            return False
    return True


def paths(adj,a,b,ban):
    todo = [(a,)]
    while todo:
        p = todo.pop()
        if p[-1] == b:
            yield p
            continue
        for y in adj[p[-1]]:
            if y not in p and y not in ban:
                todo.append(p+(y,))


def edge(x,y):
    return min(x,y),max(x,y)


def use(p):
    return {edge(x,y) for x,y in zip(p,p[1:])}


def check(adj,rng):
    if not three(adj):
        return None
    adj = [set(row) for row in adj]
    for x,y in [(0,1),(2,3)]:
        adj[x].remove(y)
        adj[y].remove(x)
    weights = {(x,y):rng.randrange(9) for x in range(len(adj)) for y in adj[x] if x<y}
    cost = lambda edges:sum(weights[e] for e in edges)
    sols=[]
    top=0
    supported=set()
    for c,d in [(2,3),(3,2)]:
        for p in paths(adj,0,c,{1,d}):
            for q in paths(adj,1,d,set(p)):
                E = use(p)|use(q)
                top=max(top,cost(E))
                supported.update(E)
                sols.append((p,q,E))
    assert sols
    count=split=single=0
    for e in weights:
        x,y=e
        for p in paths(adj,x,y,set()):
            if len(p)<3:
                continue
            C=use(p)|{e}
            if min(C)!=e:
                continue
            assert C <= supported
            count+=1
            assert cost(C)<=7*top
            V=set(p)
            def criterion(item):
                a,b,F=item
                q=F&C
                return len((set(a)|set(b))&V)-len(q), -int(bool(q&use(a)))-int(bool(q&use(b)))
            best=min((r for r in sols if r[2]&C),key=criterion)
            k,neg=criterion(best)
            assert 1<=k<=2
            if k==2:
                split+=1
                a,b,F=best
                assert V&set(a) and V&set(b)
                if neg==-1:
                    single+=1
                    assert len(V&set(a))==1 or len(V&set(b))==1
    return count,split,single


def build(n,mask):
    adj=[set() for _ in range(n)]
    for x,y in combinations(range(n),2):
        if (x,y) not in [(0,1),(2,3)]:
            take=mask&1
            mask>>=1
            if not take:
                continue
        adj[x].add(y)
        adj[y].add(x)
    return adj


if __name__ == "__main__":
    assert __debug__
    rng=Random(71289027)
    for n in range(4,8):
        outcomes=[]
        M=1<<(n*(n-1)//2-2)
        masks=range(M) if n<=6 else [rng.randrange(M) for _ in range(1200)]
        for mask in masks:
            r=check(build(n,mask),rng)
            if r is not None:
                outcomes.append(r)
        print(n, "graphs",len(outcomes),"open cycles, splits, singletons",
              *(sum(y) for y in zip(*outcomes)))
