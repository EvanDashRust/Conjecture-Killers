"""Synthetic checks of the route identities, independent of degree tests."""
from itertools import combinations
from random import Random


def key(i,j):
    return (min(i,j),max(i,j))


def paths(adj, start, dest, allow):
    todo=[(start,)]
    while todo:
        q=todo.pop()
        if q[-1] == dest:
            yield q
            continue
        for v in adj[q[-1]]-set(q):
            if v==dest or v in allow:
                todo.append(q+(v,))


def edges(q):
    return [key(i,j) for i,j in zip(q,q[1:])]


def trial(r):
    n=r.randint(4,11)
    sites=set(range(n))
    E={key(i,(i+1)%n) for i in range(n)}
    for e in combinations(range(n),2):
        if r.random() < .07:
            E.add(e)
    adj=[set() for _ in sites]
    costs={}
    for i,j in sorted(E):
        adj[i].add(j)
        adj[j].add(i)
        p=r.choice([1,1,1,1,2,3,5])
        costs[i,j]={p,p-1} if p>1 else {1}
    top=lambda q:sum(max(costs[e]) for e in edges(q))
    s,t=r.sample(range(n),2)
    whole=list(paths(adj,s,t,sites))
    P=max(whole,key=top)
    m=top(P)
    A=set(P)
    coord={P[0]:0}
    for i,j in zip(P,P[1:]):
        coord[j]=coord[i]+max(costs[key(i,j)])
    rem=sites-A
    recs=[]
    while rem:
        W={min(rem)}
        while True:
            new=set.union(*(adj[i] for i in W)) & rem
            if new<=W:
                break
            W.update(new)
        rem-=W
        feet=set.union(*(adj[i] for i in W))&A
        assert len(feet)>=2
        links={e for e in E if set(e)&W}
        recs.append((W,feet,links))
    for e in E-set(edges(P)):
        if set(e)<=A:
            recs.append((set(),set(e),{e}))
    F=set(edges(P))
    exact=var=arms=merges=0
    for W,feet,links in recs:
        routes=[]
        activated=False
        used=set()
        per={v:set() for v in feet}
        pair={}
        for x,z in combinations(sorted(feet),2):
            options=set()
            for q in paths(adj,x,z,W):
                route=set(edges(q))
                if not route<=links:
                    continue
                a=sum(max(costs[e]) for e in route if len(costs[e])>1)
                b=sum(len(costs[e])==1 for e in route)
                assert top(q)==a+b
                routes.append((q,a,b))
                vals={0}
                for e in route:
                    vals={u+v for u in vals for v in costs[e]}
                gap=abs(coord[x]-coord[z])
                assert max(vals)<=gap
                activated |= min(vals)<gap
                options |= vals
                used |= route
            assert options
            per[x]|=options
            per[z]|=options
            pair[x,z]=options
        assert used==links
        for x in feet:
            arms+=1
            for flag in (1,2):
                total=max(v[flag] for v in routes)
                near=max(v[flag] for v in routes if x in v[0])
                assert 2*near>=total
            if W:
                # Merge all feet except x to one terminal. Keep edge
                # multiplicity by testing paths separately at last steps.
                unfolded=set()
                for z in feet-{x}:
                    unfolded |= pair[key(x,z)]
                assert unfolded==per[x]
                assert max(len(pair[key(x,z)]) for z in feet-{x})*(len(feet)-1)>=len(per[x])
                merges+=1
        if not activated:
            assert all(costs[e]=={1} for e in links)
            F |= links
            exact+=1
        else:
            var+=1
    for q in whole:
        if set(edges(q))<=F:
            assert top(q)==m
    return exact,var,arms,merges


if __name__=="__main__":
    r=Random(89154514)
    data=[trial(r) for _ in range(3500)]
    print("instances",len(data))
    print("exact and active records, endpoint tests, destination counts",
          *(sum(t) for t in zip(*data)))
