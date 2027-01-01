"""Exhaust short incidence splits and threshold access on small weighted graphs."""
from collections import Counter
from itertools import combinations
from random import Random
import networkx as nx


rng=Random(9084)
cnt=Counter()


def graphdata(g):
    nbr={v:list(g[v]) for v in g}
    edges={tuple(sorted(e)):i for i,e in enumerate(g.edges)}
    def edge(x,y):
        return edges[min(x,y),max(x,y)]
    def visit(start,end,trail):
        if start==end:
            yield trail
            return
        for v in nbr[start]:
            if v not in trail:
                yield from visit(v,end,trail+[v])
    star={}
    cycles={}
    for x in g:
        for u,v in combinations(nbr[x],2):
            base=1<<edge(x,u)|1<<edge(x,v)
            witnesses=set()
            for p in visit(u,v,[x,u]):
                arc=base|sum(1<<edge(a,b) for a,b in zip(p[1:],p[2:]))
                witnesses.add(arc)
                cycles[arc]=p
            if witnesses:
                star[x,u,v]=witnesses
    marks={}
    for x in g:
        ns=nbr[x]
        for k in range(1,1<<(len(ns)-1)):
            red={v for i,v in enumerate(ns) if k>>i&1}
            desc={c for (z,u,v),ids in star.items()
                  if x==z and ((u in red)!=(v in red)) for c in ids}
            # Direct split graph, visited with a distinct start and end.
            copy=len(g)
            h={a:list(g[a]) for a in g}
            h[x]=sorted(red)
            h[copy]=sorted(set(ns)-red)
            for w in h[copy]:
                h[w]=[z if z!=x else copy for z in h[w]]
            seen=set()
            def split(v,trail,bits):
                if v==copy:
                    assert len(trail)>=4
                    seen.add(bits)
                    return
                for w in h[v]:
                    if w not in trail:
                        split(w,trail+[w],bits|1<<edge(v,x if w==copy else w))
            split(x,[x],0)
            assert seen==desc
            cnt["actual split paths"]+=len(desc)
            cnt["partitions"]+=1
            if desc:
                marks[x,k]=desc
    ps={}
    for s,t in combinations(g,2):
        ps[s,t]=[sum(1<<edge(a,b) for a,b in zip(p,p[1:])) for p in visit(s,t,[s])]
    return len(edges),marks,list(cycles),ps


def verify(g,runs):
    size,marks,cycles,ps=graphdata(g)
    within={e:[i for i in range(size) if e>>i&1]
            for e in set(cycles).union(*ps.values())}
    for j in range(runs):
        price=[1 if not j else rng.choice((1,1,2,3,7,25,90,100)) for _ in range(size)]
        costs={c:sum(price[i] for i in slots) for c,slots in within.items()}
        local=max([max(price)]+[min(costs[c] for c in m) for m in marks.values()])
        for (s,t),paths in ps.items():
            best={}
            for p in paths:
                best[costs[p]]=best.get(costs[p],0)|p
            a=0
            used=0
            for b in sorted(best):
                delta=best[b]&~used
                if a:
                    cnt["consecutive minima"]+=1
                    if delta:
                        assert b-a<=local
                        cnt["newly visible"]+=1
                    elif b-a>local:
                        cnt["hidden gap above local"]+=1
                    else:
                        cnt["no new edges"]+=1
                a=b
                used|=best[b]
            # Every contiguous gap up to the first route containing a
            # designation is paid by one of the as-yet unseen edges.
            for i in range(size):
                if used>>i&1:
                    m=min(q for q in best if best[q]>>i&1)
                    q=sorted(q for q in best if q<=m)
                    assert all(y-x<=local for x,y in zip(q,q[1:]))
                    cnt["fixed designated edges"]+=1


def repeated_vertex():
    # A cycle touching *both* copies can give a misleading
    # total after identification. Use 3+5=8 on a bouquet.
    g=nx.Graph()
    nx.add_cycle(g,[0,1,2])
    nx.add_cycle(g,[0,3,4,5,6])
    assert sorted(len(c) for c in nx.simple_cycles(g))==[3,5]
    h=g.copy()
    h.remove_edges_from([(0,1),(0,3)])
    h.add_edges_from([(7,1),(7,3)])
    assert [len(c) for c in nx.simple_cycles(h)]==[8]
    assert sorted(len(p)-1 for p in nx.all_simple_paths(h,0,7))==[3,5]
    # A new high route need not contain a single newly visible edge.
    g=nx.Graph()
    g.add_weighted_edges_from([(0,1,2),(0,2,1),(1,3,1),(2,3,2),(1,2,1)])
    pairs=[(nx.path_weight(g,p,"weight"),{tuple(sorted(e)) for e in zip(p,p[1:])})
           for p in nx.all_simple_paths(g,0,3)]
    assert {v for v,_ in pairs}=={3,5}
    assert set.union(*(e for v,e in pairs if v==3))==set.union(*(e for v,e in pairs))
    cnt["negative controls"]+=2


if __name__=="__main__":
    for g in nx.graph_atlas_g():
        if 2<=len(g)<=6 and nx.is_connected(g):
            verify(g,10)
            cnt["graphs"]+=1
    repeated_vertex()
    for x,y in sorted(cnt.items()):
        print(x,y)
