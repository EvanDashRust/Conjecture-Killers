"""Small exact audits of mass_terminals and terminal_partition."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from random import Random
import networkx as nx

rng=Random(640761)
counts=Counter()


def subset(mask):
    while mask:
        low=mask&-mask
        yield low.bit_length()-1
        mask^=low


def selection(g):
    n=len(g)
    allv=(1<<n)-1
    neigh=[sum(1<<v for v in g[u]) for u in g]
    boundary=[sum(1 for v in subset(m) if neigh[v]&~m) for m in range(allv+1)]
    for _ in range(5):
        pool=rng.randrange(1,allv+1)
        mass=pool.bit_count()
        eligible=[m for m in range(allv+1) if 2*(m&pool).bit_count()<=mass]
        chosen=0
        order=list(subset(pool))
        rng.shuffle(order)
        for i in order:
            want=chosen|1<<i
            if all((want&m).bit_count()<=boundary[m] for m in eligible):
                chosen=want
        tight=[m for m in eligible if (chosen&m).bit_count()==boundary[m]]
        union=0
        for m in tight:
            union|=m
        if mass>=2:
            assert union&pool==pool
        for a,b in zip(tight, reversed(tight)):
            if 2*((a|b)&pool).bit_count()<=mass:
                assert boundary[a|b]==((a|b)&chosen).bit_count()
                assert boundary[a&b]==((a&b)&chosen).bit_count()
                counts['tight unions']+=1
        for j in range(0,min(3,n-1)+1):
            for removed in combinations(g,j):
                biggest=max((sum((1<<x) for x in cc) for cc in
                            nx.connected_components(g.subgraph(set(g)-set(removed)))),
                            key=lambda m:(m&pool).bit_count())
                if 2*(biggest&pool).bit_count()>mass:
                    assert (chosen&biggest).bit_count()>=chosen.bit_count()-j
                    counts['retained majorities']+=1
        counts['terminal pools']+=1


def terminal_tree():
    # Test the alternative in the exceptional centroid-block step.
    for _ in range(190):
        g=nx.Graph()
        g.add_node(0)
        for j in range(rng.randint(5,18)):
            size=rng.randint(2,7)
            start=rng.choice(list(g))
            points=[start]+list(range(len(g),len(g)+size-1))
            nx.add_cycle(g,points)
        sites=set(rng.sample(list(g),rng.randint(5,len(g))))
        tree=nx.Graph()
        for i,b in enumerate(nx.biconnected_components(g)):
            tree.add_edges_from((v,('b',i)) for v in b)
        assert nx.is_tree(tree)
        centroid=None
        for v in nx.center(tree)+list(tree):
            if all(len(cc&sites)*2<=len(sites) for cc in
                   nx.connected_components(tree.subgraph(set(tree)-{v}))):
                centroid=v
                break
        assert centroid is not None
        if isinstance(centroid,tuple):
            block=set(tree[centroid])
            parts={}
            for cc in nx.connected_components(g.subgraph(set(g)-block)):
                side=set().union(*(set(g[u]) for u in cc))-cc
                assert len(side)==1
                parts.setdefault(next(iter(side)),set()).update(cc)
            for hinge, group in parts.items():
                assert 2*len(sites&group)<=len(sites)
                assert all(v in group or v==hinge for u in group for v in g[u])
                counts['attached groups']+=1
            assert len(block)+sum(map(len,parts.values()))==len(g)
        counts['centroids']+=1


def scales():
    for j in range(1,1001):
        eta=(F(1,j+3)/4)**2/800000
        beta=1/(2+eta)
        assert (1-beta)>1/(2-eta/4)
        assert beta*(1+eta)==1-beta
        # The charge on marked copies at fanout R, raised to the fourth
        # power, for the choice epsilon=1/4.
        R=128+j
        mu=F(1,200*R)
        assert 3**4<R and (1+2*mu)**4*(1-F(1,10*R))<=1
        counts['rational budgets']+=1


if __name__=='__main__':
    assert __debug__
    for g in nx.graph_atlas_g():
        if 3<=len(g)<=7 and nx.is_connected(g) and g.size()<=len(g)+1:
            selection(g)
    for n in (8,9,10):
        selection(nx.wheel_graph(n))
        selection(nx.complete_graph(n))
    terminal_tree()
    scales()
    for k,v in sorted(counts.items()):
        print(k,v)
