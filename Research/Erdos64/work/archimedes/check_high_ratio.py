"""Controls for price trees, disjoint block runs, folds and maximum-reference bins."""
from collections import Counter
from itertools import combinations
from random import Random
from fractions import Fraction
import networkx as nx

rng=Random(640856)
counts=Counter()


def val(p,x,y):
    return p[min(x,y),max(x,y)]


def path_data(g,feet):
    paths={}
    for s,t in combinations(sorted(feet),2):
        paths[s,t]=[p for u in feet[s] for v in feet[t]
                   for p in nx.all_simple_paths(g,u,v)]
    return paths


def portals():
    for i in range(310):
        k=rng.randrange(2,7)
        n=rng.randrange(2,10)
        g=nx.random_labeled_tree(n,seed=rng)
        for _ in range(rng.randrange(4)):
            g.add_edge(*rng.sample(range(n),2))
        feet={s:set(rng.sample(range(n),rng.randrange(1,min(4,n)+1)))
              for s in range(k)}
        closed=g.copy()
        for s in feet:
            closed.add_edges_from((-1-s,w) for w in feet[s])
        labels=list(range(-k,0))
        closed.add_edges_from(zip(labels,labels[1:]))
        if not nx.is_biconnected(closed):
            continue
        paths=path_data(g,feet)
        lo={e:min(len(p)+1 for p in a) for e,a in paths.items()}
        cost={e:max(len(p)+1 for p in a) for e,a in paths.items()}
        kt=nx.Graph()
        kt.add_weighted_edges_from((x,y,w) for (x,y),w in cost.items())
        mst=nx.minimum_spanning_tree(kt)
        K=max(w["weight"] for _,_,w in mst.edges(data=True))
        assert K==max(min(val(cost,x,y) for x in s for y in set(feet)-set(s))
                      for j in range(1,k) for s in combinations(feet,j))
        covered=set()
        for x,y in mst.edges():
            for p in val(paths,x,y):
                covered.update(frozenset(e) for e in zip(p,p[1:]))
        assert covered=={frozenset(e) for e in g.edges()}
        counts["ordinary edges covered"]+=len(covered)
        for b in nx.biconnected_components(g):
            if len(b)<3:
                continue
            assert all(len(c)<=2*K for c in nx.simple_cycles(g.subgraph(b)))
            counts["block caps"]+=1
        basis=nx.minimum_cycle_basis(closed)
        L=max(len(c) for c in basis)
        for j in range(1,k):
            for s in combinations(feet,j):
                assert min(val(lo,x,y) for x in s for y in set(feet)-set(s))<=L
                counts["proper crossings"]+=1
        for _ in range(25):
            used=set()
            mult=Counter()
            selected=[]
            for x,y in rng.sample(list(paths),len(paths)):
                p=rng.choice(paths[x,y])
                if used.isdisjoint(p) and max(mult[x],mult[y])<2:
                    selected.append(p)
                    used.update(p)
                    mult[x]+=1
                    mult[y]+=1
            w=nx.minimum_spanning_tree(kt.subgraph(mult)).size(weight="weight")
            assert sum(len(p)-1 for p in selected)<=3*w
            counts["tree payment"]+=1
        # Pendants with at most two incidences have an outside name in two steps.
        if k>=3:
            for v in g:
                for comp in nx.connected_components(g.subgraph(set(g)-{v})):
                    inside=[x for x in feet if feet[x]&comp]
                    if len(inside)>2:
                        continue
                    for x in inside:
                        assert min(nx.shortest_path_length(mst,x,y)
                                   for y in set(feet)-set(inside))<=2
                        assert all(len(p)<=2*K for a in feet[x]&comp
                                   for p in nx.all_simple_paths(g.subgraph(comp|{v}),v,a))
                        counts["pendant maxima"]+=1


def route_splitting():
    # Site and block nodes have opposite signs.
    for _ in range(700):
        g=nx.random_labeled_tree(34,seed=rng)
        for j in range(7):
            g.add_edge(*rng.sample(list(g),2))
        blocks=list(nx.biconnected_components(g))
        tr=nx.Graph()
        for i,c in enumerate(blocks):
            tr.add_edges_from((-1-i,v) for v in c)
        assert nx.is_tree(tr)
        starts=set(rng.sample(list(g),6))
        paid=set()
        routes=[]
        for _ in range(12):
            u,v=rng.sample(list(g),2)
            if rng.randrange(2):
                v=rng.choice(sorted(g[u]))
            p=nx.shortest_path(g,u,v)
            if not paid&set(p):
                paid.update(p)
                routes.append(nx.shortest_path(tr,u,v))
        if not routes:
            continue
        ends={p[i] for p in routes for i in (0,-1)}|{min(starts)}
        base=min(ends)
        hull=set().union(*(nx.shortest_path(tr,base,v) for v in ends))
        ht=tr.subgraph(hull)
        marks=ends|{v for v in ht if ht.degree(v)>=3}
        assert sum(ht.degree(v) for v in marks)<=4*len(ends)
        seen=set()
        for route in routes:
            for b in route[1::2]:
                if b not in marks:
                    assert b not in seen
                    seen.add(b)
            for i in route[1:-1]:
                if i in marks:
                    continue
                for j in tr[i]:
                    if j not in route:
                        component=nx.node_connected_component(tr.subgraph(set(tr)-{i}),j)
                        assert not component & ends
                        counts["private side branches"]+=1
        # Project two old gates to any route and keep only runs not at the projections.
        gates=rng.sample(list(g),2)
        for route in routes:
            marked={next(x for x in nx.shortest_path(tr,t,route[0]) if x in route)
                    for t in gates}
            for j,b in enumerate(route[1::2]):
                left,right=route[2*j],route[2*j+2]
                if {b,left,right}&marked:
                    continue
                part=nx.node_connected_component(tr.subgraph(set(tr)-{left,right}),b)
                assert not set(gates)&part
                counts["smaller chain tests"]+=1


def numbers():
    for k in range(1,32):
        # Intermediate choices measured DOWN from the maximum.
        data=[]
        for _ in range(100):
            length=rng.randrange(1,8)
            a=rng.randrange(1,9)
            data.append({a+k*r for r in range(length+1)})
        sums={0}
        for row in data:
            sums={x+y for x in sums for y in row}
        assert sums==set(range(min(sums),max(sums)+1,k))
        assert max(sums)-min(sums)==sum(max(z)-min(z) for z in data)
        counts["downward intervals"]+=1
    for j in range(1,1100):
        eta=Fraction(j,1100)
        assert 4*(eta/6)<eta and eta/6-eta/24==eta/8
        counts["fixed powers"]+=1
    for k in range(1,8):
        for i in range(100):
            rho=Fraction(1,2**k)
            c=Fraction(1,1000+i)
            J=1
            while J<=10**6/(rho*c):
                J*=2
            width=Fraction(4,J)
            assert 3*width < rho*c/8
            assert (J//4+1)*width==1+width
            assert (J//4+3)*width==1+3*width
            counts["dyadic spacing"]+=1


if __name__=="__main__":
    portals()
    route_splitting()
    numbers()
    for k in sorted(counts):
        print(k,counts[k])
