"""Physical finite tests for shared_initial_gap and shared_label_fans.

The low-graph and branch geometry is tested without any one-defect assumption.
"""
from collections import Counter
from itertools import combinations
from random import Random

import networkx as nx

rng=Random(790810)
counts=Counter()


def edge(x,y):
    return frozenset((x,y))


def path_edges(p):
    return [edge(x,y) for x,y in zip(p,p[1:])]


def rank(rows):
    piv={}
    for x in rows:
        while x:
            i=x.bit_length()
            if i not in piv:
                piv[i]=x
                break
            x ^= piv[i]
    return len(piv)


def price_gap(g,x,y,m,A,R):
    paths=list(nx.all_simple_paths(g,x,y))
    d=min(len(p)-1 for p in paths)
    assert not any(d+A<len(p)-1<=d+R for p in paths)
    assert R-A>=4*m+2*A+1 and m+R>3*(m+A)+1
    D=nx.Graph()
    for p in paths:
        if len(p)-1<=d+A:
            nx.add_path(D,p)
    f=nx.single_source_shortest_path_length(g,x)
    q=nx.single_source_shortest_path_length(g,y)
    sets=set()
    for i in range(0,d-2*m+1,2*m):
        j=i+m
        sites={v for v in D if f[v]>i and q[v]>d-j}
        assert sites.isdisjoint(sets)
        sets.update(sites)
        T=D.subgraph(sites).copy()
        T.add_nodes_from((-1,-2))
        contacts={-1:set(),-2:set()}
        for v in sites:
            for w in D[v]:
                if w not in sites:
                    assert (f[w]==i) != (q[w]==d-j)
                    side=-1 if f[w]==i else -2
                    contacts[side].add(w)
                    T.add_edge(v,side)
        assert nx.is_connected(T)
        assert nx.eccentricity(T,-1)<=2*m+A
        assert nx.shortest_path_length(T,-1,-2)==m
        for p in nx.all_simple_paths(T,-1,-2):
            assert len(p)-1<=m+A
            u=next(w for w in D[p[1]] if w in contacts[-1])
            v=next(w for w in D[p[-2]] if w in contacts[-2])
            full=nx.shortest_path(g,x,u)+p[1:-1]+nx.shortest_path(g,v,y)
            assert nx.is_simple_path(g,full) and len(full)-1<=d+A
            counts["opposite_sphere_prices"]+=1
        counts["opposite_sphere_folds"]+=1
        if max(map(len,contacts.values()))>1:
            counts["multiple_contact_folds"]+=1

    h=g.copy()
    h.remove_edges_from(D.edges)
    h.remove_nodes_from(list(nx.isolates(h)))
    sizes=[len(set(D)&c) for c in nx.connected_components(h)]
    interface=sum(k-1 for k in sizes)
    def dim(F):
        return F.number_of_edges()-len(F)+nx.number_connected_components(F)
    assert interface==dim(g)-dim(D)-dim(h)
    assert 2*interface>=sum(k for k in sizes if k>=2)
    idx={edge(u,v):i for i,(u,v) in enumerate(g.edges)}
    low={edge(u,v) for u,v in D.edges}
    vals=[]
    for p in nx.simple_cycles(g):
        if len(p)>R-A:
            continue
        edges=set(path_edges(p+p[:1]))
        assert not edges&low or edges<=low
        vals.append(sum(1<<idx[e] for e in edges))
        counts["monochromatic_cycles"]+=1
    assert dim(g)-rank(vals)>=interface
    counts["gap_graphs"]+=1


def build_chain():
    m=rng.randint(2,5)
    A=rng.randrange(m)
    R=8*m
    g=nx.Graph()
    last=0
    remaining=A
    for _ in range(rng.randint(2,5)):
        h=rng.randint(m,2*m+1)
        gain=rng.randint(0,remaining)
        remaining-=gain
        start=len(g) if g else 1
        next_=start+h-1
        nx.add_path(g,[last,*range(start,next_+1)])
        nx.add_path(g,[last,*range(next_+1,next_+h+gain),next_])
        last=next_
    old=list(g)
    for _ in range(rng.randint(1,2)):
        a,b=rng.sample(old,2)
        start=len(g)
        nx.add_path(g,[a,*range(start,start+R+len(old)),b])
    price_gap(g,0,last,m,A,R)


def spine_case():
    r=rng.randint(1,4)
    b=3*r
    g=nx.Graph()
    # Full K4-minus-edge examples are synthetic and may have internal dyadics.
    spine=[0]
    all_open=set()
    copies=[]
    for i in range(b):
        first,last=2*i,2*i+1
        a,c=2*b+2*i,2*b+2*i+1
        if i:
            g.add_edge(first-1,first)
            spine.append(first)
        g.add_edges_from([(first,a),(first,c),(a,c),(a,last),(c,last)])
        spine.extend([a,last])
        all_open.update([a,c])
        copies.append((first,a,c,last))
    labels=[10**4,10**4+1,10**4+2]
    g.add_edge(labels[0],0)
    g.add_edge(labels[1],2*b-1)
    edges=[(labels[0],0),(labels[1],2*b-1)]
    for z in labels:
        for i in range(2*b):
            if rng.randrange(3):
                continue
            h=len(g)+100
            if rng.randrange(2):
                g.add_edge(i,h)
                i=h
            if not g.has_edge(z,i):
                g.add_edge(z,i)
                edges.append((z,i))
    W=g.subgraph(set(g)-set(labels))
    _,branches=nx.multi_source_dijkstra(W,spine)
    for a,v in edges:
        pos=spine.index(branches[v][0])
        other=edges[1] if pos<=3*r else edges[0]
        assert (a,v)!=other
        for left,right in [((a,v),other)]:
            if spine.index(branches[left[1]][0])>spine.index(branches[right[1]][0]):
                left,right=right,left
            u,j=left
            w,k=right
            start=spine.index(branches[j][0])
            end=spine.index(branches[k][0])
            used = [copy for n,copy in enumerate(copies) if 3*n>=start and 3*n+2<=end]
            assert len(used)>=r
            assert not (set(branches[j]) | set(branches[k])) & all_open
            middle=spine[start:end+1]
            base=[u]+branches[j][::-1]+middle[1:-1]+branches[k]+[w]
            assert len(set(base[:-1]))==len(base)-1
            assert u==w or nx.is_simple_path(g,base)
            assert all(g.has_edge(p,q) for p,q in zip(base,base[1:]))
            for i,a1,b1,c in used:
                replacement=base[:base.index(a1)+1]+[b1]+base[base.index(a1)+1:]
                assert all(g.has_edge(p,q) for p,q in zip(replacement,replacement[1:]))
                assert len(set(replacement[:-1]))==len(replacement)-1
                counts["preserved_switches"]+=1
            counts["shared_label_cycles" if u==w else "different_label_paths"]+=1


if __name__=="__main__":
    assert __debug__
    for _ in range(180):
        build_chain()
        spine_case()
    for key in sorted(counts):
        print(key,counts[key])
    print("PASS. Mixed rank, geometry and portal substitutions only.")
