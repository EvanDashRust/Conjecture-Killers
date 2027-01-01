"""Combinatorial checks behind repeated_sections and section_packing.

The atlas graphs need not be dyadic-free.  The constructed physical lifts
are dyadic-free with extra bivalents.  None is a candidate first failure.
"""
from itertools import combinations, product
from collections import Counter
import networkx as nx


def key(x,y):
    return min(x,y),max(x,y)


def incidence(row):
    return {key(a,b) for a,b in zip(row,row[1:]+row[:1])}


def marked(graph,cycles,out):
    edges=list(graph.edges)
    for marker in edges:
        if not all(graph.degree(x)==3 for x in marker):
            continue
        out["markers"]+=1
        routes=[c-{marker} for c in cycles if marker in c]
        opened=[c for c in cycles if marker not in c]
        all_slots=set(edges)-{marker}
        assert set().union(*opened)==set().union(*routes)==all_slots
        for edge in all_slots:
            out["first"]+=1
            possible=set.union(*(c for c in routes if edge in c))-{edge}
            bad=all_slots-possible-{edge}
            assert len(bad)<=1
            out["blocked"]+=len(bad)
            assert possible==set().union(*(c for c in opened if edge not in c))
            for pair in combinations(all_slots-{edge},2):
                # No three flagged slots if every route uses at most one.
                assert possible.intersection(pair)
                out["triple"]+=1


def compress(graph,marks,out):
    vertices=set(graph)
    left=vertices-marks
    masks={x:1<<x for x in vertices}
    neighbors={x:sum(masks[y] for y in graph[x]) for x in vertices}
    pieces=[]
    for k in range(len(left),0,-1):
        for row in combinations(left,k):
            u=sum(masks[x] for x in row)
            if any((v&u)==u for v,N in pieces):
                continue
            b=0
            for x in row:
                b|=neighbors[x]
            b&=~u
            if b.bit_count()>2 or not nx.is_connected(graph.subgraph(row)):
                continue
            assert b.bit_count()==2
            assert not any(u&(v|N) for v,N in pieces)
            pieces.append((u,b))
    core=vertices.copy()
    for u,b in pieces:
        core-={x for x in vertices if masks[x]&u}
    g=nx.Graph(graph.subgraph(core))
    for u,b in pieces:
        x,y=[x for x in core if b&masks[x]]
        g.add_edge(x,y)
        out["groups"]+=1
    assert len(core)>=3 and nx.is_biconnected(g)
    for k in range(1,len(core-marks)+1):
        for row in combinations(core-marks,k):
            assert len(set().union(*(set(g[x]) for x in row))-set(row))>=3
    out["tests"]+=1


def atlas():
    out=Counter()
    for g in nx.graph_atlas_g():
        if len(g)<3 or not nx.is_biconnected(g):
            continue
        vs=set(g)
        fixed={v for v in g if g.degree(v)<3}
        for k in range(max(0,3-len(fixed)),len(vs-fixed)+1):
            for extras in combinations(vs-fixed,k):
                compress(g,fixed|set(extras),out)
        if nx.node_connectivity(g)>=3:
            out["rigid"]+=1
            marked(g,[incidence(c) for c in nx.simple_cycles(g)],out)
    print("Atlas biconnected tests",out["tests"],"two-contact sets",out["groups"])
    print("Rigid graphs",out["rigid"],"ordered marker / first choices",out["first"],
          "incompatible partners",out["blocked"],"triple checks",out["triple"])


def true_lifts():
    # A cycle of odd-cycle sections with either single leads or direct
    # identifications. Every other section is reserved, the intervening
    # ones can still vary. Use both ways to close a nested section.
    totals=Counter()
    for m,r in product((2,3,5,7),(3,4,5)):
        for leads in (0,1):
            k=2*r
            g=nx.Graph()
            pos=0
            def walk(a,n,last=None):
                nonlocal pos
                assert n>=1
                goal=pos+n if last is None else last
                path=[a]+list(range(pos+1,pos+n))+[goal]
                pos+=n-(last is not None)
                for x,y in zip(path,path[1:]):
                    assert x!=y and not g.has_edge(x,y)
                    g.add_edge(x,y)
                return path
            rows=[]
            fixed=[]
            x=0
            for i in range(k):
                if i and leads:
                    q=walk(x,1)
                    fixed.append(q)
                    x=q[-1]
                a=walk(x,m)
                b=walk(x,m+1,a[-1])
                rows.append((a,b))
                x=a[-1]
            take=[set(p+q) for p,q in rows[::2]]
            assert len(set.union(*take))==sum(map(len,take))
            P=1<<(k*(m+1)+k+1).bit_length()
            length=P+1-k*m-(k-1)*leads
            endpoint=x
            close=walk(x,length,0)
            assert nx.is_biconnected(g) and min(dict(g.degree()).values())==2
            expected={frozenset(incidence(a+b[-2:0:-1])) for a,b in rows}
            # The nesting is as an open chain or on its exterior cycle.
            prices=set()
            for choices in product(range(2),repeat=k):
                path=[0]
                for i,(row,z) in enumerate(zip(rows,choices)):
                    if i and leads:
                        path+=fixed[i-1][1:]
                    assert path[-1]==row[z][0]
                    path+=row[z][1:]
                assert path[-1]==endpoint and len(set(path))==len(path)
                c=path+close[1:-1]
                assert len(c)==P+1+sum(choices) and len(set(c))==len(c)
                assert all(g.has_edge(*e) for e in incidence(c))
                assert P<len(c)<2*P
                prices.add(len(c))
                expected.add(frozenset(incidence(c)))
                totals["tuples"]+=1
            assert prices==set(range(P+1,P+k+2))
            actual={frozenset(incidence(c)) for c in nx.simple_cycles(g)}
            assert actual==expected and len(actual)==2**k+k
            assert all(len(c)&(len(c)-1) for c in actual)
            totals["cycles"]+=len(actual)
            totals["graphs"]+=1
    print("Physical graphs",totals["graphs"],"price tuples",totals["tuples"],
          "all cycles independently enumerated",totals["cycles"])


def bounded_slots():
    count=0
    for b in range(5,16):
        sets=[{a,a+1,p,d} for p in range(4,b)
              for d in range(1,(p-2)//2+1)
              for a in range(d,p)]
        for k in range(1,2*(1+3*b*b)+4):
            prices=1
            for i in range(k):
                S=sets[(i*i+k*b+3*i)%len(sets)]
                nxt=0
                for shift in S:
                    nxt|=prices<<shift
                prices=nxt
            low=(prices&-prices).bit_length()-1
            high=prices.bit_length()-1
            if k>=b:
                w=high-low-2*b*b+1
                if w>0:
                    assert ((prices>>(low+b*b))&((1<<w)-1))==(1<<w)-1
            for a in {0,k//2,k+1}:
                p=high+a
                d=low+a
                assert p<=b*k+1 and p-2*d>=k-1
                if k>=2*(1+3*b*b):
                    assert (p-2*d-3*b*b)*(2*b+2)>=p
                count+=1
    print("Serial join and terminal margin tests",count)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    atlas()
    true_lifts()
    bounded_slots()
