"""Short residual paths, interval ranks, whole supports, and small deletion certificates."""
from collections import Counter
from itertools import combinations
from fractions import Fraction
from random import Random
import networkx as nx


def subsets(g,f):
    for k in range(f+1):
        yield from combinations(sorted(g), k)


def residual(g,A,B,cnt):
    a,b=-2,-1
    d=nx.DiGraph()
    d.add_nodes_from([a,b])
    d.add_edges_from((2*v,2*v+1) for v in g)
    d.add_edges_from((2*u+1,2*v) for u in g for v in g[u])
    d.add_edges_from((a,2*v) for v in A)
    d.add_edges_from((2*v+1,b) for v in B)
    nx.set_edge_attributes(d,1,"capacity")
    r=d.copy()
    j=0
    while nx.has_path(r,a,b):
        p=nx.shortest_path(r,a,b)
        free=[i for i in g if r.has_edge(2*i,2*i+1)]
        f=g.subgraph(free)
        for c in nx.connected_components(f):
            for v in c:
                nearby=nx.single_source_shortest_path_length(f,v,cutoff=1)
                idx=[i for i,t in enumerate(p) if t>=0 and t%2==0 and t//2 in nearby]
                if len(idx)>1:
                    assert max(idx)-min(idx)<=4
                    cnt['intervals']+=1
        for x,y in zip(p,p[1:]):
            r.remove_edge(x,y)
            r.add_edge(y,x)
        cnt['augmentations']+=1
        j+=1
    assert j==nx.maximum_flow_value(d,a,b)


def sparsify(g,f):
    s=nx.Graph()
    s.add_nodes_from(g)
    for u,v in g.edges():
        if any(not nx.has_path(nx.restricted_view(s,holes,[]),u,v)
               for holes in subsets(set(s)-{u,v},f)):
            s.add_edge(u,v)
    return s


def protect(g,T,f,cnt):
    A=set(T)
    s=nx.Graph()
    s.add_nodes_from(T)
    for j in range(f+1):
        J=g.subgraph(sorted(A)).copy()
        guide={}
        for c in nx.connected_components(g.subgraph(set(g)-A)):
            near={v for v in A if c.intersection(g[v])}
            for u,v in combinations(sorted(near),2):
                if not J.has_edge(u,v):
                    J.add_edge(u,v)
                    guide[u,v]=frozenset(c)
        L=sparsify(J,f)
        for holes in subsets(J,f):
            def part(h):
                return {frozenset(c) for c in nx.connected_components(nx.restricted_view(h,holes,[]))}
            assert part(L)==part(J)
            cnt['pair certificate tests']+=1
        groups={}
        for x,y in L.edges():
            u,v=sorted((x,y))
            if (u,v) not in guide:
                s.add_edge(u,v)
            else:
                c=guide[u,v]
                for z in u,v:
                    w=min(c.intersection(g[z]))
                    s.add_edge(z,w)
                    groups.setdefault(c,set()).add(w)
        for c,feet in groups.items():
            # Each set is covered by a unit-ball center chosen greedily.
            h=g.subgraph(c)
            labels={}
            for v in sorted(c):
                if v not in labels:
                    for w in [v,*sorted(h[v])]:
                        labels.setdefault(w,v)
            q=nx.Graph()
            q.add_nodes_from(labels.values())
            q.add_edges_from((labels[u],labels[v]) for u,v in h.edges() if labels[u]!=labels[v])
            for u,v in nx.minimum_spanning_edges(q,data=False):
                path=nx.shortest_path(h,u,v)
                assert len(path)<=4
                nx.add_path(s,path)
            for v in feet:
                nx.add_path(s,nx.shortest_path(h,v,labels[v]))
        A.update(s)
    for holes in subsets(g,f):
        def part(h):
            return {frozenset(c & T) for c in nx.connected_components(nx.restricted_view(h,holes,[]))
                    if c & T}
        assert part(g)==part(s)
        cnt['support tests']+=1


if __name__=='__main__':
    cnt=Counter()
    rng=Random(640052)
    for g in nx.graph_atlas_g():
        if not 3<=len(g)<=6 or not nx.is_connected(g):
            continue
        order=sorted(g)
        rng.shuffle(order)
        A=set(order[:len(g)//2])
        residual(g,A,set(g)-A,cnt)
        protect(g,set(order[:3]),2,cnt)
        cnt['atlas']+=1
    for _ in range(24):
        g=nx.gnp_random_graph(11,rng.uniform(.14,.7),seed=rng)
        residual(g,set(range(5)),set(range(6,11)),cnt)
        protect(g,{0,1,3,7,9},2,cnt)
    for i in range(1,251):
        delta=Fraction(i,1000)
        beta=(1-delta)/(2-delta)
        assert Fraction(1,2)-delta/16-beta>=3*delta/16
        assert 2-2*beta==1+delta/(2-delta)
    print("Connected atlas orders 3 through 6, 24 seeded graphs of order 11, 250 exact exponents.")
    print(sorted(cnt.items()))
