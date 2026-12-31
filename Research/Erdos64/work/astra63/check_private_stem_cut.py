"""Direct checks of contact radius and the simultaneous changes of labels."""
from random import Random
from collections import deque


def reach(adj, s, allowed):
    d={s:0}
    q=deque([s])
    while q:
        x=q.popleft()
        for z in adj[x]:
            if z in allowed and z not in d:
                d[z]=d[x]+1
                q.append(z)
    return d


def test_contacts(rng):
    noncomplete=0
    for _ in range(2000):
        n=rng.randrange(2,41)
        m=rng.randrange(2,12)
        W=set(range(n))
        C=set(range(n,n+m))
        g={x:set() for x in W|C}
        def link(u,v):
            g[u].add(v)
            g[v].add(u)
        for x in range(1,n):
            link(x,rng.randrange(x))
        for y in sorted(C):
            link(y,rng.randrange(n))
        for i in range(rng.randrange(n)):
            link(rng.randrange(n),rng.randrange(n+m))
        D={c:reach(g,c,W) for c in C}
        h=max(min(D[c][x] for c in C) for x in W)
        aux={c:{b for b in C-{c} if min(D[c][v]+1 for v in g[b])<=2*h+1}
             for c in C}
        assert len(reach(aux,n,C))==m
        noncomplete+=any(len(aux[c])<m-1 for c in C)
    print("contact graphs",2000,"noncomplete",noncomplete)


def test_renewal(rng):
    max_depth=0
    for rep in range(2000):
        n=rng.randrange(1,31)
        live=set(range(n))
        W={}
        marked={-1}
        for i in sorted(live):
            path=[-1]+rng.sample(range(n,n+10),rng.randrange(10))+[i]
            g={u:set() for u in path}
            for u,v in zip(path,path[1:]):
                g[u].add(v)
                g[v].add(u)
            W[i]=g
        rounds=0
        while live:
            rounds+=1
            eligible={i:{x for x in W[i] if x not in marked and W[i][x]&marked}
                      for i in live}
            assert all(eligible.values())
            M={}
            for i in sorted(live):
                available=eligible[i]-set(M.values())
                if available:
                    M[i]=rng.choice(sorted(available))
            marked.update(M.values())
            live-=set(M)
            live-=marked
            assert all(eligible[i]<=marked for i in live)
            assert all(len(set(W[i])-marked)<=10-rounds for i in live)
        assert rounds<=10
        max_depth=max(max_depth,rounds)
    # Ten separate columns can be exposed in succession.
    print("reassignment systems",2000,"maximum rounds",max_depth)


if __name__=='__main__':
    rng=Random(628827)
    test_contacts(rng)
    test_renewal(rng)
