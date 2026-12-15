"""Exhaustive physical paths, matchings and cycles for the named four-port controls."""
from itertools import combinations
from collections import Counter
import sys


def graph(n,edges):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        assert u!=v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    return adj


def paths(g,s,t,forbidden=frozenset()):
    def dfs(seq):
        u=seq[-1]
        if u==t:
            yield tuple(seq)
        else:
            for v in sorted(g[u]-set(seq)-forbidden):
                yield from dfs(seq+[v])
    return list(dfs([s]))


def cyc(g):
    out=[]
    for s in range(len(g)):
        def dfs(seq):
            u=seq[-1]
            if len(seq)>2 and s in g[u] and seq[1]<u:
                out.append(tuple(seq))
            for v in sorted(g[u]-set(seq)):
                if v>s:
                    dfs(seq+[v])
        dfs([s])
    return out


def linkages(g,ports):
    z,*others=ports
    answer={}
    for w in others:
        u,v=sorted(set(others)-{w})
        A=paths(g,z,w,{u,v})
        B=paths(g,u,v,{z,w})
        joint=[(a,b) for a in A for b in B if set(a).isdisjoint(b)]
        answer[((z,w),(u,v))]=(A,B,joint)
    return answer


def add_route(edges,nextv,s,t,k):
    seq=[s,*range(nextv,nextv+k-1),t]
    edges.extend(zip(seq,seq[1:]))
    return nextv+k-1


def run():
    edges=[(0,1),(0,2),(1,2),(0,4),(4,3),(1,5),(5,3),(2,6),(6,7),(7,3)]
    g=graph(8,edges)
    assert [len(row) for row in g]==[3,3,3,3,2,2,2,2]
    print("K4 region internal circuits",sorted({len(c) for c in cyc(g)}))
    for pair,(_,_,joint) in linkages(g,[4,5,6,7]).items():
        print("K4 linkage physical component lengths",pair,
              sorted({(len(a)-1,len(b)-1) for a,b in joint}))
    n=add_route(edges,8,4,5,7)
    n=add_route(edges,n,6,7,6)
    full=graph(n,edges)
    available=cyc(full)
    sizes={len(c) for c in available}
    assert sizes=={3,5,6,7,9,10,11,12,13,14,18,19} and n==19
    print("completed K4, orders by degree",dict(Counter(map(len,full))),
          "all simple circuit lengths",sorted(sizes))
    # Two independently good three-poles. All cross-pair paths require seam 0--7.
    base=[e for i,e in enumerate(combinations(range(7),2)) if 439472>>i&1]
    merged=graph(14,base+[(u+7,v+7) for u,v in base]+[(0,7)])
    pts=[u for u,nb in enumerate(merged) if len(nb)==2]
    print("two 439472 regions plus one seam",pts,"internal circuits",
          sorted({len(c) for c in cyc(merged)}))
    assert pts==[1,2,8,9] and all(len(nb) in (2,3) for nb in merged)
    for pair,(A,B,joint) in linkages(merged,pts).items():
        sums=sorted({len(a)+len(b)-2 for a,b in joint})
        print("merged matching",pair,"individual third-port-avoiding lengths",
              sorted({len(a)-1 for a in A}),sorted({len(b)-1 for b in B}),
              "simultaneous sums",sums)
        assert A and B
        if pair[0]!=(1,2):
            assert not sums


if __name__=="__main__":
    run()
