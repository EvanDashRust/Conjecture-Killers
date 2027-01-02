"""Finite interfaces for the all-visits bill. No guard constants measured."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random
import json
import networkx as nx
from check_separator import prices


def price_arrays(C, inc):
    labels = sorted(inc)
    P,d = {},{}
    for x,y in combinations(labels,2):
        paths=prices(C,inc,x,y)
        P[x,y]=P[y,x]=max(map(len,paths))-1
        d[x,y]=d[y,x]=min(map(len,paths))-1
    R=max(Fraction(P[p],d[p]) for p in P)
    return P,d,R


def tree_check(C, inc, counts):
    P,d,R = price_arrays(C,inc)
    T = nx.Graph()
    B = list(nx.biconnected_components(C))
    circ = {}
    for i,b in enumerate(B):
        big = max(C)+1+i
        circ[big] = max(map(len,nx.simple_cycles(C.subgraph(b))),default=2)
        T.add_edges_from((big,v,{"weight":circ[big]}) for v in b)
    M = nx.Graph()
    M.add_weighted_edges_from((x,y,d[x,y]) for x,y in combinations(inc,2))
    tree = nx.minimum_spanning_tree(M)
    m = tree.size(weight="weight")
    whole=C.copy()
    for x in inc:
        T.add_edge(x,min(inc[x]),weight=1)
        whole.add_edges_from((x,v) for v in inc[x])
    Q=list(v for v in T if v>=0 and T.degree(v)==1)
    while Q:
        v=Q.pop()
        if T.degree(v)!=1:
            continue
        w=next(iter(T[v]))
        T.remove_node(v)
        if T.degree(w)==1 and w>=0:
            Q.append(w)
    assert nx.is_tree(T)
    for x,y in combinations(inc,2):
        assert d[x,y] <= R*nx.shortest_path_length(whole,x,y)
        walk = nx.shortest_path(T,x,y)
        assert sum(circ.get(v,0) for v in walk) <= 2*P[x,y]
    W=T.size(weight="weight")
    assert W <= (4*R+1)*m
    total = 0
    for v in T:
        if T.degree(v)<3:
            continue
        amounts=[]
        for w in T[v]:
            leaves=[x for x in inc if nx.shortest_path(T,v,x)[1]==w]
            assert leaves
            amounts.append(min(nx.shortest_path_length(T,v,x,weight="weight") for x in leaves))
        assert sum(min(amounts[:i]+amounts[i+1:]) for i in range(len(amounts))) <= sum(amounts)
        total += sum(amounts)
        counts["branch_blocks" if v in circ else "branch_sites"]+=1
    assert total<=5*W
    counts["owners"]+=1
    counts["repeated_names"]+=sum(len(t)>1 for t in inc.values())


def panel_check(C,inc,gates,counts):
    # One outer access at each of two different gates. A selected label
    # can have several incidences inside the panel, and equal an outer name.
    u,v=gates
    l=-1
    for e,f in ((-1,-2),(-2,-1),(-2,-3)):
        J=C.copy()
        J.add_edges_from([(u,100),(v,101),(101,102)])
        full={x:set(ns) for x,ns in inc.items()}
        full.setdefault(e,set()).add(100)
        full.setdefault(f,set()).add(102)
        P,d,R=price_arrays(J,full)
        X=C.copy()
        X.add_edges_from((l,x) for x in inc[l])
        terminals=(u,v,l)
        distances={k:nx.shortest_path_length(X,*k) for k in combinations(terminals,2)}
        diameter=max(distances.values())
        lower=diameter+5
        for x,y in combinations(terminals,2):
            for p in nx.all_simple_paths(X,x,y):
                visit = bool(set(p[1:-1]).intersection(terminals))
                assert len(p)-1 <= (4 if visit else 2)*R*R*lower
                counts["repeated_exit"]+=l in (e,f)
                counts["interior_portal"]+=visit
                counts["segments"]+=1
        counts["panels"]+=1


def star_parity(counts):
    for n in range(1,6):
        for thirds in product((0,1),repeat=n):
            g=nx.Graph()
            # Gates are 0..n, exterior path is n+1..n+3.
            nx.add_path(g,[0,n+1,n+2,n+3,n])
            for i,r in enumerate(thirds):
                g.add_edges_from([(-i-1,i),(-i-1,i+1)])
                if r:
                    g.add_edge(-i-1,n+2)
            basis=nx.cycle_basis(g)
            support=[]
            for c in basis:
                support.append({tuple(sorted(e)) for e in zip(c,c[1:]+c[:1])})
            events=Counter()
            for flags in product((0,1), repeat=len(basis)):
                on=set()
                for i,x in enumerate(flags):
                    if x:
                        on ^= support[i]
                visits=Counter(v for x in on for v in x)
                for x in g:
                    assert visits[x]%2==0
                    if x<0:
                        assert visits[x] in (0,2)
                events.update(on)
                counts["even_sets"] += 1
            for u,v in g.edges():
                if min(u,v)<0:
                    assert 2*events[tuple(sorted((u,v)))] == 2**len(basis)
                    counts["cyclic_spokes"]+=1


def panel_groups(counts):
    # Loss accounting for the grouping: every nontrivial panel consists of
    # at most two single-name portions plus one cell, including empty stretches.
    choices=[set(),{1},{2},{3},{1,2},{1,2,3}]
    for n in range(1,7):
        for units in product(choices,repeat=n):
            panels=[]
            x=0
            seen=set()
            for i,u in enumerate(units):
                seen |= u
                if len(seen)>=2:
                    panels.append([x,i,i+1])
                    x=i+1
                    seen=set()
            if not panels:
                assert len(set.union(*units))<2
                continue
            panels[-1][-1]=n
            for l,j,r in panels:
                assert len(set().union(*units[l:j]))<2
                assert len(set().union(*units[j+1:r]))<2
                assert len(set().union(*units[l:r]))>=2
                counts["panel_groups"]+=1


def main():
    rng=Random(64464)
    counts=Counter()
    for C in nx.graph_atlas_g():
        if not 2<=len(C)<=6 or not nx.is_connected(C):
            continue
        for i in range(2):
            inc={x:set(rng.sample(list(C),rng.randrange(1,min(len(C),3)+1)))
                 for x in range(-rng.randrange(2,7),0)}
            tree_check(C,inc,counts)
        panel_check(C,{-1:set(rng.sample(list(C),2))},rng.sample(list(C),2),counts)
    for h in range(2,7):
        t=nx.balanced_tree(2,h)
        inc={-x-1:{x} for x in t if t.degree(x)==1}
        tree_check(t,inc,counts)
    star_parity(counts)
    panel_groups(counts)
    print("block trees and panels",json.dumps(counts,sort_keys=True))


if __name__=="__main__":
    main()
