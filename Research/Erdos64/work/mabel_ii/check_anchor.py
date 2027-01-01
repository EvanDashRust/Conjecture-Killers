"""Direct cycle covers, separator check and prescribed path obstructions."""
from collections import Counter
from itertools import combinations
import networkx as nx
def cases(g):
    es=sorted(tuple(sorted(e)) for e in g.edges)
    ix={e:1<<i for i,e in enumerate(es)}
    cs=[sum(ix[tuple(sorted(e))] for e in zip(c,c[1:]+c[:1])) for c in nx.simple_cycles(g)]
    for e,f in combinations(es,2):
        if set(e)&set(f):continue
        z=ix[e]|ix[f]; ts=[a^z for a in cs if a&z==z]
        for b in cs:
            if b&z:continue
            fs=sorted(set(b&t for t in ts),key=int.bit_count,reverse=True)
            if fs[0]==b:
                yield 1,e,f,b,tuple(ts)
                continue
            if any(fs[0] | t == b for t in fs):
                yield 2,e,f,b,tuple(ts)
                continue
            big=[]
            for a in fs:
                if all(a|d!=d for d in big):big.append(a)
            st={a|d for a in big for d in big}
            if b in st:yield 2,e,f,b,tuple(ts)
            elif any(a|d==b for a in st for d in big): yield 3,e,f,b,tuple(ts)
            elif any(a|d==b for a in st for d in st): yield 4,e,f,b,tuple(ts)
            else: raise ValueError(e,f,es,b)

def atlas():
    tally=Counter()
    pivots=Counter()
    sep=0
    all_four=0
    for g in nx.graph_atlas_g():
        if len(g)<4 or min(dict(g.degree()).values())<3:
            continue
        k=nx.node_connectivity(g)
        if k<3:
            continue
        es=sorted(tuple(sorted(a)) for a in g.edges)
        # Keep the vertex masks of the components for each possible 3-cut.
        cuts=[]
        for s in combinations(g,3):
            mask=sum(1<<i for i in s)
            sets=[sum(1<<i for i in sites)
                  for sites in nx.connected_components(g.subgraph(set(g)-set(s)))]
            cuts.append((mask,sets))
        for j,e,f,b,ts in cases(g):
            tally[k,j]+=1
            if j<=2:
                continue
            vertices=sum(1 << i for i in set().union(*(
                a for ix,a in enumerate(es) if (1<<ix)&b)))
            terminals=sum(1<<i for i in e+f)
            s=next((s for s,cs in cuts
                    if all(not (q & terminals) or not (q & vertices) for q in cs)),None)
            if s is None:
                all_four+=j==4
                continue
            sep+=1
            # Recover actual tracks from the anchored circuit after
            # deleting the two anchors. Collect all possible pivots.
            avail=set()
            for entry in ts:
                if not entry&b:
                    continue
                rest=nx.Graph()
                rest.add_edges_from(a for i,a in enumerate(es) if entry&(1<<i))
                w,u=nx.connected_components(rest)
                contacts=[sorted(v for v in p if vertices&(1<<v)) for p in (w,u)]
                a,d=sorted(contacts,key=len)
                assert len(a)==1 and len(d)>=2
                assert s&(1<<a[0])
                avail.add(a[0])
            assert 2<=len(avail)<=3
            if len(avail)==2:
                assert all(set(a)!=avail for i,a in enumerate(es) if b&(1<<i))
            if j==4:
                assert len(avail)==2
            pivots[j,len(avail)]+=1
    print("minimum integral cover by connectivity, size",dict(sorted(tally.items())))
    print("reference cycles",sum(tally.values()),"critical separator cases",sep,
          "by size, pivots",dict(sorted(pivots.items())))
    print("need four despite separate approaches",all_four)
    assert sum(n for (k,j),n in tally.items() if j==4)==10903
    assert all_four

def gaps(m,diagonals):
    g=nx.Graph()
    seam={frozenset((t,2*m-2+t)) for t in (0,1)}
    rungs={frozenset((a,a+1)) for a in range(0,2*m,2)}
    g.add_edges_from(sorted(map(sorted,rungs)))
    g.add_edges_from(sorted(map(sorted,seam)))
    for i in range(m-1):
        g.add_edges_from((2*i+a,2*(i+1)+b) for a in (0,1)
                         for b in (0,1) if a==b or diagonals)
    return g,seam,rungs


def examples():
    g=nx.complete_graph(5)
    g.remove_edge(0,2)
    assert nx.node_connectivity(g)==3
    a={frozenset(e) for e in ((0,1),(3,4))}
    marks={frozenset(e) for e in ((1,3),(1,4),(2,3),(2,4))}
    tested=pin=zero=0
    supports=set()
    for cycle in nx.simple_cycles(g):
        c={frozenset(e) for e in zip(cycle,cycle[1:]+cycle[:1])}
        if a<=c:
            assert len(c&marks)<=1
            supports.update(c&marks)
    assert supports==marks
    for diag in (False,True):
        for m in (4,5,6,7,8):
            h,seam,rungs=gaps(m,diag)
            assert nx.node_connectivity(h)==3+int(diag)
            if diag:
                thin=h.copy()
                thin.remove_edges_from(map(tuple, seam))
                cuts=[s for s in combinations(h,2)
                      if not nx.is_connected(thin.subgraph(set(h)-set(s)))]
                assert set(cuts)=={(2*i,2*i+1) for i in range(1,m-1)}
            pairs=set()
            largest=0
            for cycle in nx.simple_cycles(h):
                cs={frozenset(e) for e in zip(cycle,cycle[1:]+cycle[:1])}
                hit=frozenset(cs&rungs)
                tested+=1
                largest=max(largest,len(hit))
                if seam<=cs:
                    assert len(hit)<=2
                    pin+=1
                    if not hit:
                        zero+=1
                    if len(hit)==2:
                        pairs.add(hit)
            assert len(pairs)==m*(m-1)//2
            if diag or not m%2:
                assert largest==m
    print("sharp weighted cover, prism and four-connected strip cycles",tested,
          "both anchors",pin,"no rungs among those",zero)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    atlas()
    examples()
