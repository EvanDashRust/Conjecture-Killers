"""Exact small graphs for the outside forest and two-tree representation."""
from collections import Counter
from itertools import combinations
import networkx as nx
from check_graphs import circuits,mask_edges,edge,bitlist


def one(x):
    return x&-x


def bits(x):
    while x:
        b=one(x)
        yield b
        x-=b


def subsets(x):
    s=x
    while s:
        yield s
        s=(s-1)&x
    yield 0


def actual_graph(g):
    es=mask_edges(g)
    C=set(circuits(g,es))
    inc={v:sum(1<<i for i,e in enumerate(es) if v in e) for v in g}
    all_edges=(1<<len(es))-1
    return es,C,inc,all_edges


def outside_forest(n,es,F,cyc,inc,out):
    """Grow the old forest, hit local paths, repair each demanded cycle."""
    def is_forest(A):
        return not any(c&A==c for c in cyc)
    H=0
    covered=0
    while F&~covered:
        f=one(F&~covered)
        c=next(c for c in cyc if c&f and (c&F).bit_count()>=2 and is_forest(H|(c&~F)))
        H|=c&~F
        for q in cyc:
            if q&(F|H)==q and (q&F).bit_count()>=2:
                covered|=q&F
    C=[c for c in cyc if not (c&~(F|H))]
    local={c&F:c for c in C if (c&F).bit_count()==1}
    assert len(local)==sum((c&F).bit_count()==1 for c in C)
    assert all(c&F for c in C)
    D=0
    for f,c in local.items():
        if not c&D:
            witness=next(d for d in C if d&f and (d&F).bit_count()>=2)
            D|=one(c&~witness)
    for h in bits(D):
        if all(c&(D^h) for c in local.values()):
            D^=h
    private={h:next(f for f,c in local.items() if c&D==h) for h in bits(D)}
    assert len(private)==len(set(private.values()))
    if D:
        out["deletions"]+=D.bit_count()
    for f in bits(F):
        h=sum(h for h,v in private.items() if v==f)
        start=next(c for c in C if c&f and not c&h)
        result=start
        for a in bits(start&D):
            result^=local[private[a]]
            out["repairs"]+=1
        assert result&f and not result&D
        assert all((result&e).bit_count()%2==0 for e in inc.values())
        assert any(c&result==c and c&f for c in C)
    keep=[c for c in C if not c&D]
    assert all((c&F).bit_count()>=2 for c in keep)
    avail=0
    for c in keep:
        avail|=c
    assert avail&F==F
    out["forests"]+=1
    return avail


def parity(F,avail,inc,cyc,out):
    # Enumerate the whole cycle space by symmetric difference. Use a
    # separate greedy simple decomposition on every individual outcome.
    C=[c for c in cyc if not c&~avail]
    even={0}
    for c in C:
        if c not in even:
            even.update({x^c for x in even})
    load=Counter()
    weight={f:1+(f.bit_length()*7+F)%17 for f in bits(F)}
    best=0
    for x in even:
        assert all((x&e).bit_count()%2==0 for e in inc.values())
        best=max(best,sum(weight[f] for f in bits(x&F)))
        load.update(bits(x))
        while x:
            c=next(c for c in C if c&x==c)
            assert (c&F).bit_count()>=2
            x^=c
    assert 3*best>=2*sum(weight.values())
    assert all(2*load[f]==len(even) for f in bits(avail))
    out["spaces"]+=1
    out["outcomes"]+=len(even)


def no_triple_sets(E,C):
    # Enumerate without checking all dense subsets of the complete graph.
    covered={}
    for c in C:
        for a,b in combinations(bits(c),2):
            pair=a|b
            covered[pair]=covered.get(pair,0)|c
    def add(F,extension):
        left=extension
        for k in bits(extension):
            left^=k
            B=F|k
            if F:
                yield B
            nxt=left
            for f in bits(F):
                nxt&=~covered[f|k]
            if nxt:
                yield from add(B,nxt)
    yield from add(0,E)


def bonds(g,es):
    for s in range(1,1<<(len(g)-1)):
        A=set(bitlist(s))
        B=set(g)-A
        if not nx.is_connected(g.subgraph(A)) or not nx.is_connected(g.subgraph(B)):
            continue
        cut=sum(1<<i for i,(u,v) in enumerate(es) if (u in A)!=(v in A))
        trees=[]
        for S in (A,B):
            trees.append(nx.bfs_tree(g.subgraph(S),min(S)))
        yield cut,trees


def tree_check(F,es,C,supply,out):
    witness=next(((cut,trees) for cut,trees in supply if F&cut==F),None)
    assert witness is not None
    _,trees=witness
    root=one(F)
    split={}
    names=[(1<<i,es[i]) for i in bitlist(F)]
    for T in trees:
        own={v:sum(f for f,p in names if v in p) for v in T}
        for u,v in reversed(list(T.edges)):
            A=own[v]
            if A and A!=F:
                split[edge(u,v)]=A if not (A&root) else F^A
            own[u]|=A
    masks=set(split.values())
    assert all(not (a&b and a&~b and b&~a) for a,b in combinations(masks,2))
    out["splits"]+=len(split)
    packet={s:sum(1<<es.index(e) for e,t in split.items() if t==s) for s in masks}
    tree=nx.Graph()
    tree.add_node(F)
    for s in masks:
        parent=min((t for t in masks|{F} if t!=s and t&s==s),key=int.bit_count)
        tree.add_edge(s,parent,mask=packet[s])
    loc={f:min((t for t in masks|{F} if t&f),key=int.bit_count) for f in bits(F)}
    assert nx.is_tree(tree) and len(set(loc.values()))==len(loc)
    paths={}
    for a,b in combinations(bits(F),2):
        p=nx.shortest_path(tree,loc[a],loc[b])
        val=sum(tree[x][y]["mask"] for x,y in zip(p,p[1:]))
        assert val|a|b in C
        assert val==sum(packet[s] for s in masks if (s&(a|b)).bit_count()==1)
        paths[a|b]=val
        out["lifts"]+=1
    for M in subsets(F):
        if not M or M.bit_count()%2:
            continue
        used=0
        waiting={}
        for s in sorted(masks|{F},key=int.bit_count):
            items=[f for f in bits(M) if loc[f]==s]
            items.extend(waiting[t] for t in tree[s] if t&s==t and t in waiting)
            if len(items)%2:
                waiting[s]=items.pop()
            for e,f in zip(items[::2],items[1::2]):
                c=paths[e|f]|e|f
                assert not c&used and c in C
                used|=c
        assert F not in waiting and used&F==M
        out["paired"]+=1
    out["zero"]+=1


def main():
    out=Counter()
    for g in nx.graph_atlas_g():
        n=len(g)
        if n<3 or not nx.is_biconnected(g):
            continue
        out["blocks"]+=1
        es,C,inc,E=actual_graph(g)
        cyc=sorted(C)
        if n<=6:
            for F in subsets(E):
                if F.bit_count()<2:
                    continue
                T=outside_forest(n,es,F,cyc,inc,out)
                if n<=5 or F%137==0:
                    parity(F,T,inc,cyc,out)
        supply=list(bonds(g,es))
        for F in no_triple_sets(E,C):
            assert all((c&F).bit_count()<=2 for c in C)
            tree_check(F,es,C,supply,out)
    print("Atlas blocks",out["blocks"],"outside forests",out["forests"],
          "deleted edges",out["deletions"],"repair toggles",out["repairs"])
    print("Complete even spaces",out["spaces"],"outcomes",out["outcomes"])
    print("Triple-free sets",out["zero"],"tree splits",out["splits"],
          "real pair lifts",out["lifts"],"even requests",out["paired"])
    for k in (3,4):
        G=nx.circular_ladder_graph(k)
        es,C,_,E=actual_graph(G)
        F=sum(1<<es.index((i,i+k)) for i in range(k))
        assert nx.node_connectivity(G)==3
        assert any(F&cut==F for cut,trees in bonds(G,es))
        assert max((F&c).bit_count() for c in C)==2*(k//2)
        if k==3:
            for c in C:
                if c&F:
                    assert all(c&d for d in C if d&F)
    print("Prism sharp at 2/3. Cube has a crossing four-edge lift.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
