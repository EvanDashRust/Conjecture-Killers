"""Finite checks of the directed edge-loss parameter and block transfers.

All simple graphs through six vertices with fixed terminals are used.
No hypothesis of dyadic exclusion or a numerical asymptotic bound is inferred.
"""
from itertools import combinations


def enumerate_paths(n,adj):
    def rec(v,sites,edges,order):
        if v == n-1:
            yield edges,order
            return
        for u,e in adj[v]:
            if not (sites >> u)&1:
                yield from rec(u,sites|(1<<u),edges|(1<<e),order+[u])
    yield from rec(0,1,0,[0])


def stats(n):
    pairs = list(combinations(range(n),2))
    edge_id = {frozenset(e):i for i,e in enumerate(pairs)}
    def mask(order):
        return sum(1 << edge_id[frozenset((u,v))] for u,v in zip(order,order[1:]))
    graphs=paths=nonmin=split=0
    for index in range(1 << len(pairs)):
        adj=[[] for _ in range(n)]
        for i,(u,v) in enumerate(pairs):
            if (index >> i)&1:
                adj[u].append((v,i))
                adj[v].append((u,i))
        routes = list(enumerate_paths(n,adj))
        if not routes:
            continue
        graphs += 1
        lengths=[m.bit_count() for m,p in routes]
        d=min(lengths)
        common=set.intersection(*(set(p) for _,p in routes))
        for j,(m,p) in enumerate(routes):
            paths+=1
            if lengths[j]==d:
                continue
            smaller=[a for a,_ in routes if a.bit_count()<lengths[j]]
            lost=min((m & ~a).bit_count() for a in smaller)
            assert lost >= lengths[j]-max(a.bit_count() for a in smaller)
            q=min(smaller,key=lambda a: (m & ~a).bit_count())
            assert (m^q).bit_count() <= 2*lost-1
            nonmin+=1
            for v in common-{0,n-1}:
                prefixes=[mask(r[:r.index(v)+1]) for _,r in routes]
                suffixes=[mask(r[r.index(v):]) for _,r in routes]
                for h,other in ((prefixes,suffixes),(suffixes,prefixes)):
                    for replacement in h:
                        if replacement.bit_count() >= h[j].bit_count():
                            continue
                        split+=1
                        assert not (replacement & other[j])
                        both=replacement|other[j]
                        assert both in smaller
                        assert (m & ~both)==(h[j] & ~replacement)
                        assert (h[j] & ~replacement).bit_count()>=lost
    print("order",n,"terminal-connected graphs",graphs,"paths",paths,
          "nonminimum",nonmin,"articulation splices",split)


if __name__=="__main__":
    assert __debug__
    for n in range(2,7):
        stats(n)
